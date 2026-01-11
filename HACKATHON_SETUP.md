# Sanskruti - Hackathon Setup Guide

## 🚀 Quick Start (30 seconds)

1. **Get FREE Gemini API Key:**
   - Go to https://makersuite.google.com/app/apikey
   - Create a new API key (FREE tier)
   - Copy the key

2. **Configure Secrets:**
   - Create `.streamlit/secrets.toml` in project root
   - Add:
     ```toml
     GEMINI_API_KEY = "your-gemini-api-key-here"
     ```

3. **Run:**
   ```bash
   streamlit run app.py
   ```

## ✅ Evaluation Criteria Coverage

### 1. Working Version of Features ✓
- **End-to-end flow:** Region → Style → Complexity → Explore → Results
- **Real APIs:** Wikimedia Commons (images), Gemini (text), Wikipedia (context)
- **No crashes:** Error handling at every step

### 2. AI Integration & Innovation ✓
- **Gemini Pro (FREE tier)** for:
  - Cultural explanations
  - Step-by-step construction guides
  - Innovation narrative
- **Invisible AI:** Users interact with culture, not prompts
- **Innovation section** in UI explains the approach

### 3. Problem Statement & Value Proposition ✓
- **Problem:** Preserving 5,000-year-old Indian traditional art forms
- **Solution:** Digital platform with AI-powered cultural intelligence
- **Value:** Accessible, authentic, educational

### 4. UI Usability ✓
- Clean, minimal interface
- Clear navigation flow
- Helpful tooltips and guidance
- No clutter

### 5. Responsiveness ✓
- Mobile-safe vertical flow
- Proper Streamlit columns
- No fixed widths
- Responsive text sizing

### 6. Data Persistence ✓
- **session_state** stores:
  - User selections
  - Generated explanations
  - Exploration history
- **Optional JSON logging** on logout
- History displayed in expandable section

### 7. User Auth & Security ✓
- **Basic session-based auth:**
  - Username input (no passwords)
  - Session-scoped access
  - Clear prototype-grade disclaimer
- **Security:**
  - API keys never exposed
  - No secrets in UI
  - Proper error handling

## 🔧 Technical Stack

- **Framework:** Streamlit (single app)
- **AI:** Google Gemini Pro (FREE tier) - Text intelligence
- **Images:** Wikimedia Commons API (FREE, no auth)
- **Data:** Wikipedia REST API (FREE, no auth)
- **Deployment:** Streamlit Cloud compatible

## 📋 API Requirements

### Required (for full functionality):
- `GEMINI_API_KEY` - Get from https://makersuite.google.com/app/apikey (FREE)

### Optional (enhanced features):
- None! All other APIs are FREE and require no keys.

## 🎯 Key Features

1. **FREE Image Fetching:** Wikimedia Commons API (no auth required)
2. **AI-Powered Insights:** Gemini Pro generates cultural explanations
3. **Authentic Data:** Wikipedia integration for historical context
4. **User History:** Tracks exploration (data persistence)
5. **Basic Auth:** Simple username-based login
6. **Innovation Section:** Explains the approach to judges

## 🚨 Important Notes

- **NO fake image generation** - Uses real Wikimedia Commons images
- **NO simulated AI** - Real Gemini API calls
- **NO paid APIs required** - Everything uses FREE tiers
- **Deployable immediately** - Streamlit Cloud ready

## 📝 File Structure

```
Pune Buildathon/
├── app.py                    # Main application
├── .streamlit/
│   └── secrets.toml         # API keys (create this)
├── user_history.json        # Optional: Generated on logout
└── HACKATHON_SETUP.md       # This file
```

## 🎓 For Judges

**Innovation Highlights:**
- AI is invisible - users interact with culture, not technical interfaces
- Uses FREE APIs to make solution accessible
- Combines AI intelligence with traditional knowledge
- End-to-end working flow demonstrates real integration

**Evaluation Coverage:**
All 7 criteria explicitly addressed with working implementations.
