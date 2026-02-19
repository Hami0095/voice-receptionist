import edge_tts
import asyncio
import os
import uuid
from app.core.config import settings

class TTSService:
    def __init__(self):
        self.output_dir = "data/tts_output"
        os.makedirs(self.output_dir, exist_ok=True)

    async def generate_audio(self, text: str) -> str:
        filename = f"{uuid.uuid4()}.mp3"
        filepath = os.path.join(self.output_dir, filename)
        
        communicate = edge_tts.Communicate(text, "en-US-EmmaMultilingualNeural")
        await communicate.save(filepath)
        
        return filepath

tts_service = TTSService()
