import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # loads OPENAI_API_KEY from .env for local dev

st.set_page_config(page_title="TTS App Details", page_icon="🔊", layout="centered")

st.title("Text → Speech (TTS)")
st.caption("2026 In-Memory Implementation")

api_key = os.getenv("OPENAI_API_KEY")
# If deploying to Streamlit Cloud, keys are in st.secrets usually
if not api_key and "OPENAI_API_KEY" in st.secrets:
    api_key = st.secrets["OPENAI_API_KEY"]

if not api_key:
    st.error("Missing OPENAI_API_KEY. Add it to a .env file (local) or Secrets (deployment).")
    st.stop()

client = OpenAI(api_key=api_key)

text = st.text_area("Your text", value="Hello! I can speak now.", height=150)

col1, col2 = st.columns(2)
with col1:
    voice = st.selectbox("Voice", ["alloy", "echo", "fable", "onyx", "nova", "shimmer"], index=0)
with col2:
    model = st.selectbox("Model", ["tts-1", "tts-1-hd"], index=0)

if st.button("Generate speech"):
    if not text.strip():
        st.warning("Please enter some text.")
        st.stop()

    with st.spinner("Generating audio..."):
        try:
            # Call OpenAI TTS - handling generic binary content
            response = client.audio.speech.create(
                model=model,
                voice=voice,
                input=text
            )
            audio_bytes = response.content
            
            st.success("Done!")
            
            # Streamlit plays bytes directly - no temp files needed!
            st.audio(audio_bytes, format="audio/mp3")
            
            st.download_button(
                label="Download mp3", 
                data=audio_bytes, 
                file_name="speech.mp3", 
                mime="audio/mpeg"
            )
        except Exception as e:
            st.error(f"Error generating speech: {e}")
