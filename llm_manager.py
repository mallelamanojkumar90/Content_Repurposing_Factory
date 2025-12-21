import os
from crewai import LLM

def get_llm(model_name: str = "gpt-4o-mini", temperature: float = 0.7):
    """
    Initialize a CrewAI LLM based on the model name.
    Uses the provider/model-name format for compatibility with LiteLLM/CrewAI.
    """
    
    # OpenAI Models
    if model_name.startswith("gpt-"):
        return LLM(
            model=f"openai/{model_name}",
            temperature=temperature,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    # Anthropic Models
    elif model_name.startswith("claude-"):
        return LLM(
            model=f"anthropic/{model_name}",
            temperature=temperature,
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
    
    # Google Models
    elif model_name.startswith("gemini-"):
        return LLM(
            model=f"gemini/{model_name}",
            temperature=temperature,
            api_key=os.getenv("GOOGLE_API_KEY")
        )
    
    # Groq Models
    elif model_name.startswith(("mixtral", "llama", "gemma")):
        return LLM(
            model=f"groq/{model_name}",
            temperature=temperature,
            api_key=os.getenv("GROQ_API_KEY")
        )
    
    # Default fallback
    else:
        # Check if it might be a specific Groq model
        if "llama" in model_name.lower() or "mixtral" in model_name.lower():
            return LLM(
                model=f"groq/{model_name}",
                temperature=temperature,
                api_key=os.getenv("GROQ_API_KEY")
            )
            
        # Try as openai native if no prefix
        return LLM(
            model=f"openai/{model_name}",
            temperature=temperature,
            api_key=os.getenv("OPENAI_API_KEY")
        )
