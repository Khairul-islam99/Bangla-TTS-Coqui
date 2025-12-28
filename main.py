# main.py

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from tts_engine import synthesize_bangla
from tts_engine import tts  # মডেল লোড হয়েছে কি না চেক করার জন্য
import uuid
import os

app = FastAPI(
    title="🇧🇩 Bangla TTS API (BanglaTTS)",
    description="সিম্পল বাংলা Text-to-Speech API – মেল ও ফিমেল ভয়েস + হেলথ চেক + লম্বা টেক্সট সাপোর্ট",
    version="1.2"
)

class BanglaInput(BaseModel):
    text: str
    voice: str = "male"  # "male" বা "female"

@app.get("/")
def home():
    return {
        "message": "বাংলা TTS API চালু! 🎤",
        "endpoints": {
            "speak": "POST /speak",
            "health": "GET /health"
        },
        "tip": "ফিমেল ভয়েস বেশি মিষ্টি লাগে। লম্বা টেক্সটেও এখন ভালো কাজ করে!"
    }

@app.get("/health")
def health_check():
    """API এবং TTS মডেলের স্ট্যাটাস চেক করে"""
    try:
        # মডেল লোড হয়েছে কি না চেক (tts অবজেক্ট আছে কি না)
        if tts is not None:
            return JSONResponse({
                "status": "healthy",
                "message": "API এবং Bangla TTS মডেল সফলভাবে চালু আছে! 🎉",
                "model_loaded": True,
                "voices_available": ["male", "female"]
            })
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"মডেল লোডে সমস্যা: {str(e)}")

@app.post("/speak")
def speak(input: BanglaInput):
    if not input.text.strip():
        raise HTTPException(status_code=400, detail="টেক্সট খালি রাখা যাবে না!")
    
    if input.voice not in ["male", "female"]:
        raise HTTPException(status_code=400, detail="ভয়েস হিসেবে 'male' বা 'female' দিন।")
    
    # লম্বা টেক্সট সাপোর্টের জন্য লিমিট (যদি খুব বেশি বড় হয়)
    if len(input.text) > 2000:
        raise HTTPException(status_code=400, detail="টেক্সট খুব বড়! সর্বোচ্চ ২০০০ অক্ষর।")
    
    filename = f"bangla_{uuid.uuid4().hex}.wav"
    
    try:
        output_path = synthesize_bangla(text=input.text, voice=input.voice, filename=filename)
        return FileResponse(output_path, media_type="audio/wav", filename=filename)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"অডিও তৈরিতে সমস্যা: {str(e)}")