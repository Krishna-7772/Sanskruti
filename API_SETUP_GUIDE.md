# Image Generation API Setup Guide

## Quick Start

The application now supports **two image generation APIs**. Choose **ONE** option:

### Option 1: OpenAI DALL-E (Recommended - Most Reliable) ⭐

1. **Get API Key:**
   - Go to https://platform.openai.com/api-keys
   - Sign up or log in
   - Create a new API key
   - Copy the key (starts with `sk-`)

2. **Configure in Streamlit:**
   - Create/edit `.streamlit/secrets.toml` in your project root
   - Add:
     ```toml
     OPENAI_API_KEY = "sk-your-api-key-here"
     USE_OPENAI = true
     ```

3. **Restart the application**

### Option 2: Stability AI (Alternative)

1. **Get API Key:**
   - Go to https://platform.stability.ai/
   - Sign up or log in
   - Navigate to API Keys section
   - Create a new API key
   - Copy the key

2. **Configure in Streamlit:**
   - Create/edit `.streamlit/secrets.toml` in your project root
   - Add:
     ```toml
     STABILITY_API_KEY = "your-api-key-here"
     USE_STABILITY = true
     ```

3. **Restart the application**

## File Structure

Your project should look like this:
```
Pune Buildathon/
├── app.py
├── .streamlit/
│   └── secrets.toml  ← Create this file
└── ...
```

## Example secrets.toml

```toml
# Choose ONE option below:

# Option 1: OpenAI DALL-E (Recommended)
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
USE_OPENAI = true

# Option 2: Stability AI (Alternative)
# STABILITY_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
# USE_STABILITY = true
```

## Troubleshooting

### "Image generation is unavailable"
- ✅ Check that your API key is correct
- ✅ Verify `USE_OPENAI = true` or `USE_STABILITY = true` is set
- ✅ Restart the Streamlit app after changing secrets
- ✅ Check your API account has available credits/quota

### "API failed" error
- Check the console/terminal for detailed error messages
- Verify your API key is valid and not expired
- Check your API account billing/quota status
- Try again in a few moments (may be temporary service issue)

## Cost Information

- **OpenAI DALL-E:** ~$0.04 per image (1024x1024)
- **Stability AI:** Check current pricing at https://platform.stability.ai/pricing

## Security Note

⚠️ **Never commit `secrets.toml` to version control!**
- Add `.streamlit/secrets.toml` to your `.gitignore` file
- API keys are sensitive credentials
