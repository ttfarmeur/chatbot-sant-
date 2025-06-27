import streamlit as st
import openai
import os
from dotenv import load_dotenv
from datetime import datetime
import io

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
client = openai.OpenAI(api_key=openai_api_key)

st.set_page_config(page_title="🎱 Chatbot OpenAI", layout="wide")

langue = st.sidebar.selectbox("🌐 Langue / Language", ["Français", "English"])

with st.sidebar.expander("🕘 Historique des questions", expanded=True):
    if "messages" in st.session_state and st.session_state.messages:
        user_questions = [msg["content"] for msg in st.session_state.messages if msg["role"] == "user"]
        if user_questions:
            for i, question in enumerate(user_questions):
                if st.button(f"🔁 {question}", key=f"history_{i}"):
                    st.session_state.messages.append({"role": "user", "content": question})
                    response = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=st.session_state.messages
                    )
                    message = response.choices[0].message.content
                    if langue == "Français":
                        translated_message = message
                    else:
                        translation_response = client.chat.completions.create(
                            model="gpt-4o-mini",
                            messages=[
                                {"role": "system", "content": f"Translate the following text to English."},
                                {"role": "user", "content": message}
                            ]
                        )
                        translated_message = translation_response.choices[0].message.content
                    st.session_state.messages.append({"role": "assistant", "content": translated_message})
        else:
            st.write("Aucune question posée pour l’instant.")
    else:
        st.write("Aucune question posée pour l’instant.")

if "langue_active" not in st.session_state:
    st.session_state.langue_active = langue
    st.session_state.messages = None
elif st.session_state.langue_active != langue:
    st.session_state.langue_active = langue
    st.session_state.messages = None

texts = {
    "Français": {
        "title": "🎱 Api Langchain avec OpenAI",
        "intro": "Pose une question ou utilise les suggestions ci-dessous 👇",
        "input": "Pose ta question ici...",
        "suggestions_title": "💡 Suggestions de questions",
        "loading": "Je rédige votre réponse...",
        "clear_btn": "Effacer l'historique",
        "system_msg": "Tu es un assistant utile et concis.",
        "suggestions": ["Quels sont les symptômes du COVID ?", "Comment améliorer ma mémoire ?", "Quels sont les traitements pour le diabète ?"],
        "target_lang": "fr"
    },
    "English": {
        "title": "🎱 Langchain API with OpenAI",
        "intro": "Ask a question or use the suggestions below 👇",
        "input": "Ask your question here...",
        "suggestions_title": "💡 Suggested questions",
        "loading": "Generating your response...",
        "clear_btn": "Clear history",
        "system_msg": "You are a helpful and concise assistant.",
        "suggestions": ["What are the symptoms of COVID?", "How to improve memory?", "What are the treatments for diabetes?"],
        "target_lang": "en"
    }
}

t = texts[langue]

if st.session_state.messages is None:
    st.session_state.messages = [{"role": "system", "content": t["system_msg"]}]

st.title(t["title"])
st.markdown(t["intro"])

with st.expander(t["suggestions_title"], expanded=False):
    for i, question in enumerate(t["suggestions"]):
        if st.button(question, key=f"suggestion_{i}"):
            st.session_state.messages.append({"role": "user", "content": question})
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state.messages
            )
            message = response.choices[0].message.content

            if langue == "Français":
                translated_message = message
            else:
                translation_response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": f"Translate the following text to English."},
                        {"role": "user", "content": message}
                    ]
                )
                translated_message = translation_response.choices[0].message.content

            st.session_state.messages.append({"role": "assistant", "content": translated_message})
            st.experimental_set_query_params(refresh="true")  
            st.markdown(translated_message)

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input(t["input"])
if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner(t["loading"]):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state.messages
            )
            message = response.choices[0].message.content

            if langue == "Français":
                translated_message = message
            else:
                translation_response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": f"Translate the following text to English."},
                        {"role": "user", "content": message}
                    ]
                )
                translated_message = translation_response.choices[0].message.content

            st.markdown(translated_message)

    st.session_state.messages.append({"role": "assistant", "content": translated_message})

st.button(t["clear_btn"], on_click=lambda: st.session_state.clear())
