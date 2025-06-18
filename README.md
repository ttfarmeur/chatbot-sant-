Voici un exemple de **README.md** clair et professionnel pour ton chatbot santé multilingue utilisant l’API OpenAI avec Streamlit :

---

# 🩺 Sanobot – Chatbot Santé avec OpenAI & Streamlit

Sanobot est un assistant virtuel de santé développé en Python avec **Streamlit** et l’API **OpenAI**. Il répond à des questions générales sur la santé, analyse des images médicales (comme des photos de peau), et fonctionne en **français** et en **anglais**.

---

## 🧠 Fonctionnalités

* 💬 Chat conversationnel basé sur **GPT-4o** ou **GPT-4 Vision**
* 🌐 Support **multilingue** (français 🇫🇷 / anglais 🇬🇧)
* 🖼️ **Analyse d’images** (support PNG/JPG)
* 💡 **Suggestions** de questions fréquentes
* 🧾 **Historique** de conversation persistant
* 🔁 **Reset facile** de la session
* 🖥️ Interface utilisateur simple et fluide via Streamlit

---

## 🚀 Lancer l'application

### 1. Cloner le dépôt

```bash
git clone https://github.com/ton-utilisateur/sanobot.git
cd sanobot
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Configurer la clé API OpenAI

Créer un fichier `.env` à la racine avec :

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

> 💡 Crée ta clé ici : [https://platform.openai.com/account/api-keys](https://platform.openai.com/account/api-keys)

### 4. Lancer l'application

```bash
streamlit run app.py
```

---

## 🛠️ Dépendances

* `streamlit`
* `openai`
* `python-dotenv`

(Toutes listées dans `requirements.txt`)

---

## ⚠️ Avertissement

Sanobot est un **outil informatif**. Il ne fournit **aucun diagnostic médical** et ne remplace **pas un avis professionnel**. Toujours consulter un médecin ou un professionnel de santé en cas de doute.

---

## 📸 Aperçu

![Screenshot](assets/sanobot_screenshot.png) *(Ajoute une capture d’écran si tu en as une)*

---

## 📄 Licence

Projet sous licence MIT.
© 2025 – Développé par Aloÿs

---

Souhaite-tu que je te génère également un `requirements.txt` ?
