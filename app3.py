import streamlit as st
import ollama

st.set_page_config(
    page_title="AI Unlocked",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Unlocked")
st.write("Offline AI Assistant using Llama 3.2")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append(
        {"role":"user","content":prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = ollama.chat(
                model="llama3.2",
                messages=st.session_state.messages
            )

            answer = response["message"]["content"]

            st.markdown(answer)

    st.session_state.messages.append(
        {"role":"assistant","content":answer}
    )