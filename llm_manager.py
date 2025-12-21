import os
import sys
from crewai import LLM

def validate_api_key(key: str, provider: str) -> bool:
    """
    Validate that an API key exists and has a reasonable format.
    
    Args:
        key: The API key to validate
        provider: The provider name (for error messages)
    
    Returns:
        True if valid, False otherwise
    """
    if not key:
        return False
    
    # Basic validation - check if it's not a placeholder
    if key.startswith("YOUR-") or key.startswith("your-") or len(key) < 20:
        print(f"⚠️  Warning: {provider} API key appears to be a placeholder or invalid")
        return False
    
    return True


def get_available_providers() -> dict:
    """
    Check which LLM providers have valid API keys configured.
    
    Returns:
        Dictionary mapping provider names to their availability status
    """
    providers = {
        'openai': {
            'key': os.getenv("OPENAI_API_KEY"),
            'models': ['gpt-4o-mini', 'gpt-4o', 'gpt-4', 'gpt-3.5-turbo'],
            'available': False
        },
        'groq': {
            'key': os.getenv("GROQ_API_KEY"),
            'models': ['llama3-70b-8192', 'llama3-8b-8192', 'mixtral-8x7b-32768'],
            'available': False
        },
        'anthropic': {
            'key': os.getenv("ANTHROPIC_API_KEY"),
            'models': ['claude-3-5-sonnet-20241022', 'claude-3-opus-20240229'],
            'available': False
        },
        'google': {
            'key': os.getenv("GOOGLE_API_KEY"),
            'models': ['gemini-1.5-pro', 'gemini-1.5-flash'],
            'available': False
        }
    }
    
    # Validate each provider
    for provider, info in providers.items():
        info['available'] = validate_api_key(info['key'], provider.upper())
    
    return providers


def get_llm_with_fallback(model_name: str = "gpt-4o-mini", temperature: float = 0.7, auto_fallback: bool = True):
    """
    Initialize a CrewAI LLM with automatic fallback to available providers.
    
    Args:
        model_name: The preferred model name
        temperature: Temperature setting for the model
        auto_fallback: If True, automatically fallback to available providers on error
    
    Returns:
        Initialized LLM instance
    
    Raises:
        ValueError: If no valid API keys are configured
    """
    providers = get_available_providers()
    
    # Check if any provider is available
    available_providers = [p for p, info in providers.items() if info['available']]
    
    if not available_providers:
        error_msg = (
            "\n" + "="*80 + "\n"
            "❌ NO VALID API KEYS FOUND\n"
            "="*80 + "\n"
            "Please configure at least one LLM provider in your .env file:\n\n"
            "  OPENAI_API_KEY=sk-...\n"
            "  GROQ_API_KEY=gsk_...\n"
            "  ANTHROPIC_API_KEY=sk-ant-...\n"
            "  GOOGLE_API_KEY=...\n\n"
            "See .env.example for more details.\n"
            "="*80
        )
        print(error_msg, file=sys.stderr)
        raise ValueError("No valid LLM API keys configured")
    
    # Try to create the requested model
    try:
        llm = get_llm(model_name, temperature)
        print(f"✅ Using {model_name}")
        return llm
    except Exception as e:
        if not auto_fallback:
            raise
        
        print(f"⚠️  Failed to initialize {model_name}: {str(e)}")
        print(f"🔄 Attempting fallback to available providers...")
        
        # Try fallback providers
        for provider in available_providers:
            try:
                fallback_model = providers[provider]['models'][0]
                print(f"   Trying {provider}: {fallback_model}...")
                llm = get_llm(fallback_model, temperature)
                print(f"✅ Successfully fell back to {fallback_model}")
                return llm
            except Exception as fallback_error:
                print(f"   ❌ {provider} failed: {str(fallback_error)}")
                continue
        
        # If all fallbacks failed
        raise RuntimeError(
            f"Failed to initialize any LLM provider. "
            f"Tried: {model_name} and fallbacks {[providers[p]['models'][0] for p in available_providers]}"
        )


def get_llm(model_name: str = "gpt-4o-mini", temperature: float = 0.7):
    """
    Initialize a CrewAI LLM based on the model name.
    Uses the provider/model-name format for compatibility with LiteLLM/CrewAI.
    
    Args:
        model_name: The model name (e.g., "gpt-4o-mini", "llama3-70b-8192")
        temperature: Temperature setting for the model
    
    Returns:
        Initialized LLM instance
    
    Raises:
        ValueError: If the required API key is not configured
    """
    
    # OpenAI Models
    if model_name.startswith("gpt-"):
        api_key = os.getenv("OPENAI_API_KEY")
        if not validate_api_key(api_key, "OPENAI"):
            raise ValueError(
                "OPENAI_API_KEY is not configured or invalid. "
                "Please set it in your .env file."
            )
        return LLM(
            model=f"openai/{model_name}",
            temperature=temperature,
            api_key=api_key
        )
    
    # Anthropic Models
    elif model_name.startswith("claude-"):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not validate_api_key(api_key, "ANTHROPIC"):
            raise ValueError(
                "ANTHROPIC_API_KEY is not configured or invalid. "
                "Please set it in your .env file."
            )
        return LLM(
            model=f"anthropic/{model_name}",
            temperature=temperature,
            api_key=api_key
        )
    
    # Google Models
    elif model_name.startswith("gemini-"):
        api_key = os.getenv("GOOGLE_API_KEY")
        if not validate_api_key(api_key, "GOOGLE"):
            raise ValueError(
                "GOOGLE_API_KEY is not configured or invalid. "
                "Please set it in your .env file."
            )
        return LLM(
            model=f"gemini/{model_name}",
            temperature=temperature,
            api_key=api_key
        )
    
    # Groq Models
    elif model_name.startswith(("mixtral", "llama", "gemma")):
        api_key = os.getenv("GROQ_API_KEY")
        if not validate_api_key(api_key, "GROQ"):
            raise ValueError(
                "GROQ_API_KEY is not configured or invalid. "
                "Please set it in your .env file."
            )
        return LLM(
            model=f"groq/{model_name}",
            temperature=temperature,
            api_key=api_key
        )
    
    # Default fallback
    else:
        # Check if it might be a specific Groq model
        if "llama" in model_name.lower() or "mixtral" in model_name.lower():
            api_key = os.getenv("GROQ_API_KEY")
            if not validate_api_key(api_key, "GROQ"):
                raise ValueError(
                    "GROQ_API_KEY is not configured or invalid. "
                    "Please set it in your .env file."
                )
            return LLM(
                model=f"groq/{model_name}",
                temperature=temperature,
                api_key=api_key
            )
            
        # Try as openai native if no prefix
        api_key = os.getenv("OPENAI_API_KEY")
        if not validate_api_key(api_key, "OPENAI"):
            raise ValueError(
                "OPENAI_API_KEY is not configured or invalid. "
                "Please set it in your .env file."
            )
        return LLM(
            model=f"openai/{model_name}",
            temperature=temperature,
            api_key=api_key
        )
