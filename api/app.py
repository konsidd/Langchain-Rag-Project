from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
from langchain_ollama import OllamaLLM
import uvicorn

load_dotenv()

app = FastAPI(
    title="LangChain Server",
    version="1.0",
    description="A Simple API Server"
)

# ✅ Create LLM instance FIRST
llm = OllamaLLM(model="llama3")

# ✅ Route 1: raw LLaMA
add_routes(app, llm, path="/llama")

# ✅ Prompt template
prompt = ChatPromptTemplate.from_template(
    "Write a short poem about {topic} in 100 words."
)

# ✅ Route 2: poem chain
add_routes(app, prompt | llm, path="/poem")

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
