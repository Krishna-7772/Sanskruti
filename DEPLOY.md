Deployment checklist

1) Add project to GitHub repository.
2) Ensure `requirements.txt` contains required packages: `streamlit`, `requests`, `Pillow`.
3) Do NOT commit `.streamlit/secrets.toml`. Instead, set secrets in your hosting platform:
   - Streamlit Cloud: go to your app settings → Secrets and add `GEMINI_API_KEY` and `USE_GEMINI=true`.
4) On Streamlit Cloud, point app to `app.py` and deploy.
5) View logs on the Streamlit app page if the Gemini API fails. The app now surfaces `gemini_error` messages in the UI and prints diagnostics to the server logs.

Notes:
- The app uses Wikimedia Commons for images (no auth needed) and Gemini Pro (text) for cultural explanations (requires `GEMINI_API_KEY`).
- If Gemini returns 401/403, ensure the key is valid and the Generative Language API is enabled in your Google Cloud project.