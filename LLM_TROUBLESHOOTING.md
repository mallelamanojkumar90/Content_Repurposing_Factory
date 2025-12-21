# 🔧 LLM Connection Troubleshooting Guide

This guide helps you diagnose and fix LLM connection issues in the Content Repurposing Factory.

## Quick Diagnosis

Run these diagnostic scripts to identify the issue:

```bash
# Test OpenAI API connection specifically
python diagnose_openai.py

# Test all LLM providers and fallback functionality
python test_llm_connection.py
```

## Common Errors and Solutions

### Error: "Failed to connect to OpenAI API: Connection error"

This error typically means one of the following:

#### 1. Invalid or Expired API Key

**Symptoms:**

- Error mentions "authentication" or "401"
- API key is old or was regenerated

**Solution:**

```bash
# Get a new API key from OpenAI
# Visit: https://platform.openai.com/api-keys

# Update your .env file
OPENAI_API_KEY=sk-proj-your-new-key-here
```

#### 2. Network Connectivity Issues

**Symptoms:**

- Error mentions "connection", "timeout", or "network"
- Other internet services work fine

**Solution:**

- Check if you're behind a corporate firewall
- Try using a VPN if OpenAI is blocked in your region
- Check OpenAI status: https://status.openai.com/

#### 3. Quota or Billing Issues

**Symptoms:**

- Error mentions "quota exceeded" or "429"
- You've used up your free credits

**Solution:**

```bash
# Check your usage and billing
# Visit: https://platform.openai.com/usage
# Add payment method: https://platform.openai.com/account/billing
```

### Error: "No valid LLM API keys configured"

**Symptoms:**

- Application won't start
- Error message lists all providers as unavailable

**Solution:**

1. **Create a .env file** (if it doesn't exist):

   ```bash
   cp .env.example .env
   ```

2. **Add at least one API key**:

   ```bash
   # Option 1: OpenAI (most common)
   OPENAI_API_KEY=sk-proj-your-key-here

   # Option 2: Groq (free, fast)
   GROQ_API_KEY=gsk_your-key-here

   # Option 3: Anthropic Claude
   ANTHROPIC_API_KEY=sk-ant-your-key-here

   # Option 4: Google Gemini
   GOOGLE_API_KEY=your-key-here
   ```

3. **Restart your application**

## Using Alternative LLM Providers

If OpenAI isn't working, the Content Repurposing Factory supports automatic fallback to other providers:

### Groq (Recommended Alternative - Free & Fast)

1. **Get API Key:**

   - Visit: https://console.groq.com/
   - Sign up for free
   - Generate an API key

2. **Configure:**

   ```bash
   # Add to .env
   GROQ_API_KEY=gsk_your-key-here
   ```

3. **Use:**
   ```python
   # The system will automatically fallback to Groq if OpenAI fails
   factory = ContentRepurposingFactory(
       youtube_url="...",
       llm_model="llama3-70b-8192"  # Explicitly use Groq
   )
   ```

### Anthropic Claude

1. **Get API Key:**

   - Visit: https://console.anthropic.com/
   - Create an account
   - Generate an API key

2. **Configure:**

   ```bash
   # Add to .env
   ANTHROPIC_API_KEY=sk-ant-your-key-here
   ```

3. **Use:**
   ```python
   factory = ContentRepurposingFactory(
       youtube_url="...",
       llm_model="claude-3-5-sonnet-20241022"
   )
   ```

### Google Gemini

1. **Get API Key:**

   - Visit: https://makersuite.google.com/app/apikey
   - Create an API key

2. **Configure:**

   ```bash
   # Add to .env
   GOOGLE_API_KEY=your-key-here
   ```

3. **Use:**
   ```python
   factory = ContentRepurposingFactory(
       youtube_url="...",
       llm_model="gemini-1.5-flash"
   )
   ```

## Automatic Fallback Feature

The Content Repurposing Factory now includes **automatic fallback**:

- If your primary LLM provider fails, it automatically tries other configured providers
- No code changes needed - just configure multiple API keys
- The system will use the first working provider

**Example:**

```bash
# Configure multiple providers in .env
OPENAI_API_KEY=sk-proj-...
GROQ_API_KEY=gsk_...
ANTHROPIC_API_KEY=sk-ant-...

# If OpenAI fails, it will automatically try Groq, then Anthropic
```

## Testing Your Configuration

### Test 1: Check API Keys

```bash
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('OpenAI:', '✅' if os.getenv('OPENAI_API_KEY') else '❌'); print('Groq:', '✅' if os.getenv('GROQ_API_KEY') else '❌')"
```

### Test 2: Test Connection

```bash
python diagnose_openai.py
```

### Test 3: Test Full System

```bash
python test_llm_connection.py
```

## Environment Variable Issues

### Windows

**Set temporarily (current session):**

```powershell
$env:OPENAI_API_KEY="sk-proj-your-key-here"
```

**Set permanently:**

1. Search for "Environment Variables" in Windows
2. Click "Environment Variables"
3. Add new user variable: `OPENAI_API_KEY`

**Or use .env file (recommended):**

- Create `.env` file in project root
- Add: `OPENAI_API_KEY=sk-proj-your-key-here`

### Linux/Mac

**Set temporarily:**

```bash
export OPENAI_API_KEY="sk-proj-your-key-here"
```

**Set permanently:**

```bash
# Add to ~/.bashrc or ~/.zshrc
echo 'export OPENAI_API_KEY="sk-proj-your-key-here"' >> ~/.bashrc
source ~/.bashrc
```

**Or use .env file (recommended):**

```bash
# Create .env file
echo 'OPENAI_API_KEY=sk-proj-your-key-here' > .env
```

## Still Having Issues?

### Check Logs

The application creates detailed logs:

- `transcript_debug.log` - Transcript extraction logs
- Console output - LLM initialization messages

### Verify Installation

```bash
# Check if all dependencies are installed
pip list | grep -E "crewai|openai|langchain"

# Reinstall if needed
pip install -r requirements.txt
```

### Check Python Version

```bash
python --version
# Should be Python 3.8 or higher
```

### Get Help

1. **Check the error message carefully** - it often contains the solution
2. **Run diagnostic scripts** - they provide specific guidance
3. **Try alternative providers** - Groq is free and works well
4. **Check provider status pages**:
   - OpenAI: https://status.openai.com/
   - Anthropic: https://status.anthropic.com/
   - Groq: https://status.groq.com/

## Best Practices

1. **Use .env file** for API keys (never commit to git)
2. **Configure multiple providers** for redundancy
3. **Monitor your usage** to avoid quota issues
4. **Keep API keys secure** - never share them
5. **Rotate keys regularly** for security

---

**Need more help?** Check the main README.md or create an issue in the repository.
