from langchain.agents import create_agent
from langchain_groq import ChatGroq
from Tools import scrape_url
import os
from dotenv import load_dotenv

load_dotenv()

# model setup
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)

# 2nd agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )