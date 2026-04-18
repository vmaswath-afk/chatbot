import streamlit as st
import requests
from auth import register_user, login_user
from rag import search_context

# ---------- SESSION ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- SIDEBAR ----------
if st.session_state.logged_in:
    menu = ["Chatbot", "Logout"]
else:
    menu = ["Login", "Register"]

choice = st.sidebar.selectbox("Menu", menu)

# ---------- REGISTER ----------
if choice == "Register":
    st.title("📝 Register")

    new_user = st.text_input("Username")
    new_pass = st.text_input("Password", type="password")

    if st.button("Register"):
        if new_user and new_pass:
            try:
                register_user(new_user, new_pass)
                st.success("Account created! Please login.")
            except:
                st.error("Username already exists!")
        else:
            st.warning("Please fill all fields")

# ---------- LOGIN ----------
elif choice == "Login":
    st.title("🔐 Login")

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if login_user(user, pwd):
            st.session_state.logged_in = True
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid credentials")

# ---------- CHATBOT ----------
elif choice == "Chatbot" and st.session_state.logged_in:

    st.title("💼 HR AI Assistant")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask HR...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.markdown(user_input)

        # 🔥 RAG
        context = search_context(user_input)

        prompt = f"""
You are an HR assistant.

Context:
{context}

Question:
{user_input}

Answer clearly and professionally:
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()["response"]

        with st.chat_message("assistant"):
            st.markdown(result)

        st.session_state.messages.append({"role": "assistant", "content": result})

# ---------- LOGOUT ----------
elif choice == "Logout":
    st.session_state.logged_in = False
    st.session_state.messages = []
    st.success("Logged out successfully")
    st.rerun()