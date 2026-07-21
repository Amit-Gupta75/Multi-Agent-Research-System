from langchain.agents import create_agent
from langchain_groq import ChatGroq
import os
from Tools import web_search
from dotenv import load_dotenv

load_dotenv()

# model setup
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

# 1st agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )