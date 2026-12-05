import os 
from dotenv import load_dotenv

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY: 
    raise ValueError("Tavily API key not found.")