from fastapi import FastAPI
from groq_agent import ask_agent

app = FastAPI()

@app.get("/ask")
def ask(query: str):
    return {"answer": ask_agent(query)}
