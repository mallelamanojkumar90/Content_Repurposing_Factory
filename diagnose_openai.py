"""
Quick diagnostic script to test OpenAI API connection
This will help identify if the issue is with the API key or network connectivity
"""
import os
import sys

print("="*80)
print("🔍 OPENAI API CONNECTION DIAGNOSTIC")
print("="*80)

# Check if API key is set
api_key = os.getenv("OPENAI_API_KEY")

print("\n📋 Step 1: API Key Check")
print("-"*80)

if not api_key:
    print("❌ OPENAI_API_KEY environment variable is NOT set")
    print("\n💡 Solution:")
    print("   1. Create a .env file in the project root")
    print("   2. Add: OPENAI_API_KEY=your-api-key-here")
    print("   3. Restart your terminal/application")
    sys.exit(1)

if api_key.startswith("YOUR-") or api_key.startswith("your-"):
    print("❌ OPENAI_API_KEY appears to be a placeholder")
    print(f"   Current value: {api_key[:20]}...")
    print("\n💡 Solution:")
    print("   Replace the placeholder with your actual OpenAI API key")
    print("   Get one from: https://platform.openai.com/api-keys")
    sys.exit(1)

print(f"✅ API key is set")
print(f"   Format: {api_key[:10]}...{api_key[-4:]}")
print(f"   Length: {len(api_key)} characters")

# Try to import OpenAI
print("\n📋 Step 2: OpenAI Library Check")
print("-"*80)

try:
    from openai import OpenAI
    print("✅ OpenAI library is installed")
except ImportError as e:
    print(f"❌ OpenAI library is not installed: {e}")
    print("\n💡 Solution:")
    print("   Run: pip install openai")
    sys.exit(1)

# Try to make a simple API call
print("\n📋 Step 3: API Connection Test")
print("-"*80)

try:
    print("Attempting to connect to OpenAI API...")
    client = OpenAI(api_key=api_key)
    
    # Make a minimal API call
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Say 'test'"}],
        max_tokens=5
    )
    
    print("✅ Successfully connected to OpenAI API!")
    print(f"   Response: {response.choices[0].message.content}")
    
except Exception as e:
    error_str = str(e).lower()
    
    print(f"❌ Failed to connect to OpenAI API")
    print(f"   Error: {e}")
    
    print("\n💡 Possible causes and solutions:")
    
    if "authentication" in error_str or "invalid" in error_str or "401" in error_str:
        print("   • Your API key is invalid or expired")
        print("     → Get a new key from: https://platform.openai.com/api-keys")
        print("     → Make sure you copied the entire key")
    
    elif "quota" in error_str or "billing" in error_str or "429" in error_str:
        print("   • You've exceeded your quota or have billing issues")
        print("     → Check your usage: https://platform.openai.com/usage")
        print("     → Add payment method: https://platform.openai.com/account/billing")
    
    elif "connection" in error_str or "network" in error_str or "timeout" in error_str:
        print("   • Network connectivity issue")
        print("     → Check your internet connection")
        print("     → Check if you're behind a firewall/proxy")
        print("     → Try using a VPN if OpenAI is blocked in your region")
    
    else:
        print("   • Unknown error - see error message above")
        print("     → Try again in a few moments")
        print("     → Check OpenAI status: https://status.openai.com/")
    
    print("\n🔄 Alternative: Use a different LLM provider")
    print("   The Content Repurposing Factory supports multiple providers:")
    print("   • Groq (free, fast): https://console.groq.com/")
    print("   • Anthropic Claude: https://console.anthropic.com/")
    print("   • Google Gemini: https://makersuite.google.com/app/apikey")
    
    sys.exit(1)

print("\n" + "="*80)
print("✅ ALL CHECKS PASSED!")
print("="*80)
print("\n💡 Your OpenAI API connection is working correctly.")
print("\n" + "="*80)
