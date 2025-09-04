
import os
from dotenv import load_dotenv
from langchain.agents import initialize_agent, Tool
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def calculator_tool(x: str) -> str:
    try:
        return str(eval(x))
    except Exception as e:
        return f"Error: {e}"

tools = [Tool(name="Calculator", func=calculator_tool, description="Performs math")]

agent = initialize_agent(tools=tools, llm=llm, agent="zero-shot-react-description", verbose=True)

def ask_agent(query: str):
    return agent.run(query)
