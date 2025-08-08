import streamlit as st
import openai
import requests
import os

# Load API keys securely: prefer Streamlit secrets, fall back to env vars locally
try:
    ELEVENLABS_API_KEY = st.secrets["ELEVENLABS_API_KEY"]
    OPENAI_API_KEY = st.secrets["OPENAI_API_KEY"]
except Exception:
    ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not ELEVENLABS_API_KEY or not OPENAI_API_KEY:
    st.error("❌ Missing API keys. Add them to .streamlit/secrets.toml or environment variables.")
    st.stop()

openai.api_key = OPENAI_API_KEY

# ---- API helpers ----
def transcribe_audio_elevenlabs(audio_file):
    """Send uploaded audio to ElevenLabs STT and return the transcript text."""
    url = "https://api.elevenlabs.io/v1/speech-to-text"
    headers = {"xi-api-key": ELEVENLABS_API_KEY}
    files = {"file": (audio_file.name, audio_file, audio_file.type or "application/octet-stream")}
    try:
        response = requests.post(url, headers=headers, files=files, timeout=90)
        response.raise_for_status()
        data = response.json()
        text = data.get("text", "").strip()
        if not text:
            raise ValueError("Transcription came back empty.")
        return text
    except requests.exceptions.RequestException as e:
        st.error(f"🔴 ElevenLabs request failed: {e}")
    except ValueError as e:
        st.error(f"🔴 {e}")
    return None

def generate_report(transcription, model="gpt-4", style="Formal"):
    """Generate a radiology report from a transcript via OpenAI Chat Completions."""
    if not transcription:
        return None

    style_map = {
        "Formal": "formal, structured, suitable for the medical record",
        "Concise": "succinct, bullet-pointed where appropriate",
        "Teaching": "include brief explanatory notes for trainees"
    }
    style_text = style_map.get(style, "formal")

    system_prompt = (
        "You are an experienced consultant radiologist. Draft a high-quality radiology report "
        f"in a {style_text} style. Include standard sections and avoid hallucinating findings."
    )
    user_prompt = (
        "Use the following spoken case summary/transcript to produce the report. "
        "If details are missing, state reasonable uncertainties explicitly.\n\n"
        f"--- TRANSCRIPT START ---\n{transcription}\n--- TRANSCRIPT END ---"
    )

    try:
        resp = openai.ChatCompletion.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        st.error(f"🔴 OpenAI error: {e}")
        return None

# ---- UI ----
def main():
    st.set_page_config(page_title="Radiology Report Generator", page_icon="🩻")
    st.title("🩻 Radiology Report Generator")
    st.caption("Transcribe speech with ElevenLabs and draft a report with ChatGPT.")

    with st.expander("Settings", expanded=False):
        model_choice = st.selectbox("OpenAI model", ["gpt-4", "gpt-4o-mini", "gpt-3.5-turbo"], index=0)
        style_choice = st.selectbox("Report style", ["Formal", "Concise", "Teaching"], index=0)

    audio_file = st.file_uploader("Upload audio (.mp3 or .wav)", type=["mp3", "wav"])

    if audio_file is not None:
        st.audio(audio_file)
        if st.button("Generate Report"):
            with st.spinner("🎙️ Transcribing audio with ElevenLabs..."):
                transcription = transcribe_audio_elevenlabs(audio_file)
            if transcription:
                st.success("✅ Transcription complete")
                st.text_area("Transcription", transcription, height=200)

                with st.spinner("📝 Generating radiology report with OpenAI..."):
                    report = generate_report(transcription, model=model_choice, style=style_choice)
                if report:
                    st.success("✅ Report generated")
                    st.text_area("Radiology Report", report, height=320)

                    st.download_button(
                        "Download report (.txt)",
                        data=report.encode("utf-8"),
                        file_name="radiology_report.txt",
                        mime="text/plain",
                    )

if __name__ == "__main__":
    main()
