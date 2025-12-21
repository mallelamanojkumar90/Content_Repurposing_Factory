"""
Quick status check - shows which LLM providers are available
"""
import os
import sys

# Try to load .env
try:
    from dotenv import load_dotenv
    load_dotenv()
except:
    pass

print("\n" + "="*80)
print("🔍 LLM PROVIDER STATUS CHECK")
print("="*80 + "\n")

providers = {
    'OpenAI': os.getenv('OPENAI_API_KEY'),
    'Groq': os.getenv('GROQ_API_KEY'),
    'Anthropic': os.getenv('ANTHROPIC_API_KEY'),
    'Google': os.getenv('GOOGLE_API_KEY')
}

configured = []
for name, key in providers.items():
    if key and len(key) > 20 and not key.startswith('YOUR-'):
        status = "✅ Configured"
        configured.append(name)
    else:
        status = "❌ Not configured"
    
    print(f"{name:15} {status}")

print("\n" + "="*80)
if configured:
    print(f"✅ {len(configured)} provider(s) configured: {', '.join(configured)}")
    print("\n💡 The Content Repurposing Factory will use these providers.")
    print("   If one fails, it will automatically try the next one.")
else:
    print("❌ No LLM providers configured!")
    print("\n💡 Add at least one API key to your .env file:")
    print("   OPENAI_API_KEY=sk-...")
    print("   GROQ_API_KEY=gsk_...")

print("="*80 + "\n")
