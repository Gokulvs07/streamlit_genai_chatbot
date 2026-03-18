import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")


st.set_page_config(

    page_title="ChatBot",
    page_icon="💻",
    layout="centered",
)

st.title(
"🧊 GENAI ChatBot"
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

##Show chat History

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
)

user_input=st.chat_input("Ask Chatbot...")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.chat_history.append({"role":"user","content":user_input})

    response=llm.invoke(
        input=[{"role":"system","content":"you are a helful assistant"},*st.session_state.chat_history]
    )
    assistant_resp=response.content
    st.session_state.chat_history.append({"role":"assistant","content":assistant_resp})

    with st.chat_message("assistant"):
        st.markdown(assistant_resp)