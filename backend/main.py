import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# Load env vars from the parent directory or current directory
load_dotenv(dotenv_path="../.env") 
# Fallback if running from within backend dir
load_dotenv()

app = FastAPI()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("WARNING: OPENAI_API_KEY not found in environment variables.")

client = OpenAI(api_key=api_key)

class TTSRequest(BaseModel):
    text: str
    voice: str = "alloy"
    model: str = "tts-1"

@app.post("/generate-speech")
async def generate_speech(request: TTSRequest):
    if not api_key:
         raise HTTPException(status_code=500, detail="OpenAI API Key not configured on server.")
    
    try:
        response = client.audio.speech.create(
            model=request.model,
            voice=request.voice,
            input=request.text
        )
        # Return raw audio bytes
        return Response(content=response.content, media_type="audio/mpeg")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok"}
