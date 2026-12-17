import io, sys, torch
import soundfile as sf
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

sys.path.append("/app/Spark-TTS")
from cli.SparkTTS import SparkTTS

app = FastAPI()
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = SparkTTS("/app/Spark-TTS-0.5B", device)

class TTSRequest(BaseModel):
    text: str
    gender: str = "female"
    pitch: str = "moderate"
    speed: str = "moderate"

@app.post("/tts")
def synthesize(req: TTSRequest):
    with torch.no_grad():
        wav = model.inference(req.text, gender=req.gender, pitch=req.pitch, speed=req.speed)
    buffer = io.BytesIO()
    sf.write(buffer, wav, samplerate=model.sample_rate, format="WAV")
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="audio/wav")