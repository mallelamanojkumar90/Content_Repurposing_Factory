import os
from dotenv import load_dotenv
from llm_manager import get_llm

load_dotenv()

try:
    print("Testing LLM instantiation for llama3-70b-8192...")
    llm = get_llm("llama3-70b-8192")
    print(f"LLM object type: {type(llm)}")
    print(f"LLM model: {llm.model}")
    
    # Try a simple call if possible, or just check attributes
    print("Success!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
