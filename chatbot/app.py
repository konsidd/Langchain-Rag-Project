import streamlit as st
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Streamlit UI
st.title("LangChain demo with OpenAI API")
input_text = st.text_input("Search the topic you want")

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that translates English to French."),
        ("user", "Question: {question}"),
    ]
)

# OpenAI LLM
llm = ChatOpenAI(model="gpt-4o-mini")  # use mini to save cost
output_parser = StrOutputParser()

# Chain
chain = prompt | llm | output_parser

# Run chain
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)
