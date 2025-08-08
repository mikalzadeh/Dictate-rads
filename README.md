# 🩻 Radiology Report Generator

Transcribes spoken radiology case summaries with **ElevenLabs STT** and drafts a report with **OpenAI**.

## Features
- Upload `.mp3` / `.wav`
- ElevenLabs transcription
- GPT-generated report (choose model + style)
- Download report as `.txt`

---

## Local Setup

```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

Add your API keys to `.streamlit/secrets.toml`:

```toml
OPENAI_API_KEY = "sk-your-openai-key"
ELEVENLABS_API_KEY = "your-elevenlabs-key"
```

Run:
```bash
streamlit run app.py
```

---

## Deploy to Streamlit Community Cloud

1. Push this folder to a **public GitHub repo**.
2. Go to **streamlit.io/cloud** → **New app**.
3. Select your repo/branch; set **Main file path** to `app.py`.
4. Click **Deploy**.
5. In **App → Settings → Secrets**, paste:
   ```toml
   OPENAI_API_KEY = "sk-your-openai-key"
   ELEVENLABS_API_KEY = "your-elevenlabs-key"
   ```
6. Redeploy if prompted. Your app will be at a URL like:
   `https://<your-username>-radiology-report-app.streamlit.app`

---

## Repo Structure

```
radiology-report-app/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .streamlit/
    └── secrets.example.toml  # template; copy to secrets.toml locally
```

---

## Notes
- Keep **real** secrets out of git; use Streamlit Cloud **App Secrets** in production.
- Model + style are selectable in the UI; adjust the prompt in `app.py` if you have a preferred house style.
