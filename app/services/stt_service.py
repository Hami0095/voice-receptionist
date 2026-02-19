import os
from faster_whisper import WhisperModel
from app.core.config import settings
import torch

class STTService:
    def __init__(self):
        self._model = None

    @property
    def model(self):
        if self._model is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
            self._model = WhisperModel(settings.WHISPER_MODEL, device=device, compute_type="float32" if device == "cpu" else "float16")
        return self._model

    def transcribe(self, audio_path: str) -> str:
        segments, info = self.model.transcribe(audio_path, beam_size=5)
        text = " ".join([segment.text for segment in segments])
        return text.strip()

stt_service = STTService()
