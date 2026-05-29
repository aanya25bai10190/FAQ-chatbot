import streamlit as st
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from data import faq_data

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI FAQ Chatbot", page_icon="🤖")

st.title("🤖 Smart FAQ Chatbot")
st.markdown("Fast ⚡ + AI-powered 🧠")

# ---------------- SIDEBAR ----------------
st.sidebar.title("📌 About")
st.sidebar.info("Hybrid chatbot using TF-IDF (fast) + AI embeddings (smart)")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.chat_history = []

# ---------------- DATA ----------------
questions = [item["question"] for item in faq_data]

# ---------------- TF-IDF (FAST) ----------------
@st.cache_data
def load_tfidf():
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(questions)
    return vectorizer, vectors

tfidf_vectorizer, tfidf_vectors = load_tfidf()

# ---------------- AI MODEL (LAZY LOAD) ----------------
@st.cache_resource
def load_model():
    return SentenceTransformer('paraphrase-MiniLM-L3-v2')  # fast model

# ---------------- SESSION ----------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- NLP FUNCTION ----------------
def get_answer(user_input):
    # STEP 1: FAST TF-IDF
    user_vec = tfidf_vectorizer.transform([user_input])
    tfidf_scores = cosine_similarity(user_vec, tfidf_vectors)[0]

    best_idx = np.argmax(tfidf_scores)
    best_score = tfidf_scores[best_idx]

    if best_score > 0.6:
        return faq_data[best_idx]["answer"], best_score, "⚡ Fast Mode"

    # STEP 2: AI fallback
    model = load_model()
    question_embeddings = model.encode(questions)
    user_embedding = model.encode([user_input])

    ai_scores = cosine_similarity(user_embedding, question_embeddings)[0]

    best_idx = np.argmax(ai_scores)
    best_score = ai_scores[best_idx]

    if best_score < 0.5:
        return "🤔 I’m not sure I understand. Try rephrasing.", best_score, "🤖 AI Mode"

    return faq_data[best_idx]["answer"], best_score, "🤖 AI Mode"

# ---------------- INPUT ----------------
user_input = st.text_input("💬 Type your question:")

# Suggestions
st.write("💡 Try asking:")
for q in questions[:3]:
    st.write("-", q)

# ---------------- SEND ----------------
if st.button("Send"):
    if user_input.strip():
        st.session_state.chat_history.append(("You", user_input))

        response, score, mode = get_answer(user_input)

        full_response = f"{response}<br><small>Confidence: {score:.2f} | {mode}</small>"
        st.session_state.chat_history.append(("Bot", full_response))

# ---------------- CHAT UI (CHATGPT STYLE) ----------------
st.markdown("""
<style>
.chat-container {
    display: flex;
    flex-direction: column;
}

.user-msg {
    background-color: #DCF8C6;
    color: #000000;
    padding: 12px;
    border-radius: 12px;
    margin: 6px 0;
    max-width: 70%;
    align-self: flex-end;
    font-size: 15px;
}

.bot-msg {
    background-color: #2b2b2b;
    color: #ffffff;
    padding: 12px;
    border-radius: 12px;
    margin: 6px 0;
    max-width: 70%;
    align-self: flex-start;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='chat-container'>", unsafe_allow_html=True)

for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"<div class='user-msg'><b>You:</b><br>{message}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-msg'><b>Bot:</b><br>{message}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- ADD FAQ ----------------
st.markdown("---")
st.subheader("➕ Add New FAQ")

new_q = st.text_input("New Question")
new_a = st.text_input("New Answer")

if st.button("Save FAQ"):
    if new_q and new_a:
        faq_data.append({"question": new_q, "answer": new_a})
        st.success("FAQ added successfully!")

# ---------------- FAQ VIEW ----------------
with st.expander("📚 View FAQs"):
    for item in faq_data:
        st.markdown(f"**Q:** {item['question']}")
        st.markdown(f"**A:** {item['answer']}")
        st.markdown("---")