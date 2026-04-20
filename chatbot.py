from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

#Load the Environment Variables
load_dotenv()

#Streamlit Pagesetup
st.set_page_config(
    page_title="ChatBot",
    page_icon="🤖",
    layout="centered",
)

st.title("🗪 Generative AI ChatBot")

#Initiate Chat History  (session state is dct obj that remains persistent thorught the runs, helps for continuos interaction)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

#Show Chathistory (Displays user message and corresponding assistant response)
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#LLM Initiation
llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    temperature = 0.0,
)

#Input Box
user_prompt = st.chat_input("Ask Chatbot")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(
        input = [{"role": "system", "content": "You are a helpful assistant"}, *st.session_state.chat_history] 
    )

    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
