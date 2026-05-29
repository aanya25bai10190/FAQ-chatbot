# 🤖 Smart FAQ Chatbot

A fast and intelligent FAQ chatbot built using **Streamlit**, combining **TF-IDF (fast search)** and **AI embeddings (semantic understanding)** to deliver accurate and quick responses.

---

## 🚀 Features

* ⚡ **Fast Responses** using TF-IDF
* 🧠 **AI Understanding** using Sentence Transformers
* 🔄 **Hybrid Model** (Speed + Accuracy)
* 💬 **ChatGPT-style UI**
* 📊 **Confidence Score Display**
* ➕ **Add New FAQs Dynamically**
* 🗑 **Clear Chat Option**
* 📚 **FAQ Viewer**

---

## 🛠 Tech Stack

* Python
* Streamlit
* scikit-learn (TF-IDF)
* Sentence Transformers (AI embeddings)
* NumPy

---

## 📁 Project Structure

```
faq-chatbot/
│
├── app.py
├── data.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/aanya25bai/FAQ-chatbot.git
cd FAQ-chatbot
```

---

### 2️⃣ Create virtual environment

```
python -m venv venv
```

Activate it:

* **Windows (PowerShell):**

```
.\venv\Scripts\Activate.ps1
```

* **Windows (CMD):**

```
venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Run the app

```
streamlit run app.py
```

---

## 🌐 Live Demo

👉 https://language-translator-app-hw774tqpxxxvybs7hyhlx7.streamlit.app/

---

## 🧠 How It Works

1. User enters a question
2. TF-IDF quickly finds the closest match
3. If confidence is low → AI embeddings take over
4. Best answer is returned with confidence score

---

## 📸 UI Preview

* ChatGPT-style interface
* Clean chat bubbles
* Left/right message alignment

---

## 🎯 Use Cases

* Customer support bots
* College helpdesk systems
* FAQ automation
* Beginner NLP projects

---

## 👩‍💻 Author

**Aanya Yadav**

---

## ⭐ Contribute

Feel free to fork the repo and improve the chatbot!

---

## 📜 License

This project is open-source and free to use.
