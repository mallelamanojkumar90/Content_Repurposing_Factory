import os
from dotenv import load_dotenv

load_dotenv()

keys = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY", "GROQ_API_KEY"]
for key in keys:
    val = os.getenv(key)
    if val:
        print(f"{key}: SET (length {len(val)})")
    else:
        print(f"{key}: NOT SET")
