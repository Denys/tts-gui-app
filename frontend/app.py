import streamlit as st
import requests
import os
import time

# Configuration
BACKEND_URL = "http://localhost:8000"

st.set_page_config(page_title="TTS App (Decoupled)", page_icon="🔊", layout="centered")

st.title("Text → Speech (TTS)")
st.caption("Frontend: Streamlit | Backend: FastAPI")

# Check backend health
try:
    requests.get(f"{BACKEND_URL}/health", timeout=1)
    st.success("Connected to Backend Server", icon="✅")
except requests.exceptions.ConnectionError:
    st.error("Backend server is offline. Please run `uvicorn main:app --reload` in the backend folder.", icon="❌")

text = st.text_area("Your text", value="Hello! This requests is sent to the backend.", height=150)


col1, col2 = st.columns(2)
with col1:
    voice = st.selectbox("Voice", ["alloy", "echo", "fable", "onyx", "nova", "shimmer"], index=0)
with col2:
    model = st.selectbox("Model", ["tts-1", "tts-1-hd"], index=0)

save_local = st.checkbox("💾 Auto-save to 'output/' folder", value=False)

if st.button("Generate speech"):
    if not text.strip():
        st.warning("Please enter some text.")
        st.stop()

    with st.spinner("Requesting audio from backend..."):
        try:
            payload = {
                "text": text,
                "voice": voice,
                "model": model
            }
            response = requests.post(f"{BACKEND_URL}/generate-speech", json=payload)
            
            if response.status_code == 200:
                audio_bytes = response.content
                st.success("Received audio!")
                st.audio(audio_bytes, format="audio/mp3")
                st.download_button(
                    label="Download mp3", 
                    data=audio_bytes, 
                    file_name="speech.mp3", 
                    mime="audio/mpeg"
                )
                
                if save_local:
                    timestamp = int(time.time())
                    filename = f"speech_{timestamp}_{voice}.mp3"
                    # Go up one level from frontend to root, then into output
                    # Assuming we run from frontend dir, output is ../output
                    # But safer to just use a relative path if we run from root?
                    # The user runs `cd frontend && streamlit run app.py`
                    # So 'output' dir is `../output` relative to CWD?
                    # Let's check structure:
                    # tts-gui-app/
                    #   frontend/app.py
                    #   output/
                    
                    save_path = os.path.join("..", "output", filename)
                    # Ensure directory exists just in case
                    os.makedirs(os.path.join("..", "output"), exist_ok=True)
                    
                    with open(save_path, "wb") as f:
                        f.write(audio_bytes)
                    st.success(f"Saved locally to: `{save_path}`")
            else:
                st.error(f"Backend Error ({response.status_code}): {response.text}")
                
        except Exception as e:
            st.error(f"Connection Error: {e}")
