import os
import time
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# --- CONFIGURATION ---
st.set_page_config(page_title="TTS App (Cloud)", page_icon="🔊", layout="centered")

# --- SETUP (Cloud & Local) ---
# 1. Try loading from .env (Local dev)
load_dotenv()

# 2. Get API key from env OR Streamlit Secrets (Cloud)
api_key = os.getenv("OPENAI_API_KEY")
if not api_key and "OPENAI_API_KEY" in st.secrets:
    api_key = st.secrets["OPENAI_API_KEY"]

# --- UI ---
st.title("Text → Speech (TTS)")
st.caption("🚀 Deployment Ready Version")

if not api_key:
    st.error("🔑 Missing OpenAI API Key!")
    st.info("Locally: Add `OPENAI_API_KEY` to your `.env` file.\n\nCloud: Add it to Streamlit 'Secrets' in the settings.")
    st.stop()

client = OpenAI(api_key=api_key)

text = st.text_area("Your text", value="Hello! I am ready to be deployed.", height=150)

col1, col2 = st.columns(2)
with col1:
    voice = st.selectbox("Voice", ["alloy", "echo", "fable", "onyx", "nova", "shimmer"], index=0)
with col2:
    model = st.selectbox("Model", ["tts-1", "tts-1-hd"], index=0)

# Cloud specific: "Local Save" is ephemeral on cloud, so we might hide it or label it.
# We'll keep it simple for deployment: Just download button.
save_local = st.checkbox("💾 Save copy to server (Ephemeral)", value=False, help="On Streamlit Cloud, these files vanish when the app restarts.")

if st.button("Generate speech"):
    if not text.strip():
        st.warning("Please enter some text.")
        st.stop()

    with st.spinner("Generating audio..."):
        try:
            # Direct OpenAI Call (Monolithic)
            response = client.audio.speech.create(
                model=model,
                voice=voice,
                input=text
            )
            audio_bytes = response.content
            
            # 1. Success UI
            st.success("Generated successfully!")
            st.audio(audio_bytes, format="audio/mp3")
            
            # 2. Download Button
            st.download_button(
                label="⬇️ Download MP3", 
                data=audio_bytes, 
                file_name=f"speech_{voice}.mp3", 
                mime="audio/mpeg"
            )
            
            # 3. Server Save (Optional)
            if save_local:
                timestamp = int(time.time())
                filename = f"speech_{timestamp}_{voice}.mp3"
                os.makedirs("output", exist_ok=True)
                with open(f"output/{filename}", "wb") as f:
                    f.write(audio_bytes)
                st.info(f"Saved to server path: `output/{filename}`")
                
        except Exception as e:
            st.error(f"Error: {e}")
