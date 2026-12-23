import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY is missing")
if not MODEL:
    raise ValueError("OPENROUTER_MODEL is missing")