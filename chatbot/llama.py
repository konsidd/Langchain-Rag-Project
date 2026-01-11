import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM

# Load environment variables
load_dotenv()

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that translates English to French."),
        ("user", "Question: {question}"),
    ]
)

# Streamlit UI
st.title("LangChain demo with OpenAI API")
input_text = st.text_input("Search the topic you want")

# OpenAI LLM
llm = OllamaLLM(model="llama3")  # use mini to save cost
output_parser = StrOutputParser()
# Chain
chain = prompt | llm | output_parser

# Run chain
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)