from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
import os 
import uvicorn
from langchain_community.llms import Ollama
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="LangChain API",
    version="1.0",
    description="API for LangChain"
)

llm1= Ollama(model="llama2")
llm2= Ollama(model="gemma3")

prompt1= ChatPromptTemplate.from_template("write me essay on the {topic} in 100 words")
prompt2= ChatPromptTemplate.from_template("Write a short story on the {topic} in 100 words")

add_routes(
    app,
    prompt1 | llm1,
    path="/diet"
)

add_routes(
    app,
    prompt2 | llm2,
    path="/movies"
)


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
