# Streamlit Cloud Deploy Checklist ✅

1) **GitHub Repo**
   - Create a public repo (e.g., `radiology-report-app`)
   - Push all files in this folder

2) **App Settings**
   - On https://streamlit.io/cloud → New app
   - Repo: your-username/radiology-report-app
   - Branch: main (or your default)
   - Main file path: `app.py`

3) **Secrets (required)**
   - In your Streamlit app → Settings → Secrets
   - Paste:
     ```toml
     OPENAI_API_KEY = "sk-your-openai-key"
     ELEVENLABS_API_KEY = "your-elevenlabs-key"
     ```

4) **Test**
   - Upload a short `.wav` and confirm transcription + report
   - If errors: check the app logs in Streamlit Cloud

5) **Iterate**
   - Commit to GitHub → Cloud auto-redeploys
