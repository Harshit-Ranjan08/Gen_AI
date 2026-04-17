from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os 
from dotenv import load_dotenv

load_dotenv()  ## load .env file first

os.environ["LANGCHAIN_TRACING_V2"] = "true"    ## langsmith tracing
langchain_api_key = os.getenv("LANGCHAIN_API_KEY")
if langchain_api_key:
    os.environ["LANGCHAIN_API_KEY"] = langchain_api_key

## prompt template
prompt= ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. lease response to the user query."),
    ("user", "{question}"),
])

## streamlit framework
st.title("Chatbot")
input_text = st.text_input("search the text you want:") 

## LLM
llm = Ollama(model="llama2")
output_parser = StrOutputParser()

## chain
chain = prompt | llm | output_parser

## response
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)