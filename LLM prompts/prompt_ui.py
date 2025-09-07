from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
import streamlit as st 
from dotenv import load_dotenv

load_dotenv()

st.header("Research Tool")

user_input = st.text_input('Enter your prompt')

if st.buttom:
    st.text('some random text')
    
