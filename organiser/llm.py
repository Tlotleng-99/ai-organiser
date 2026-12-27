import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing.")

if not model:
    raise ValueError("GROQ_MODEL is missing.")

client = Groq(api_key=api_key)