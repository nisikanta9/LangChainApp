import streamlit as st
from backend import get_response

# Page Configuration
st.set_page_config(
    page_title = "LangChain Chatbot",
    page_icon = "🤖"
)

# UI Header
st.title("🤖 Smart Chatbot Developed by Nisikanta Sahoo")
st.write("Ask your questions to AI !!!")

# User Input
question = st.text_input("Enter your question")

if st.button("Ask AI"):
    if question.strip():
        with st.spinner("Thinking......."):
            response = get_response(question)
        st.subheader("AI Response")
        st.success(response)
    else:
        st.warning("Please enter a valid question")
