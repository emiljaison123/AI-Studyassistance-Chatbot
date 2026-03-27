import streamlit as st
from config import get_model

model = get_model()

st.set_page_config(
    page_title="SmartStudyBot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 SmartStudyBot - AI Study Assistant")

st.sidebar.title("Controls")

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask your question...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    try:

        response = model.generate_content(user_input)

        reply = response.text

    except Exception as e:

        reply = f"Error: {e}"

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)