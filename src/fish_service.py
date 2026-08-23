import os
import time
from pathlib import Path

import requests


API_URL = "https://api.fish.audio/v1/tts"
MODEL_NAME = "s2.1-pro-free"

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


class FishAudioService:

    def __init__(self):
        self.api_key = os.getenv("FISH_API_KEY")

        if not self.api_key:
            raise RuntimeError(
                "FISH_API_KEY is not set. "
                "Set it in the environment before running the app."
            )

    def generate(
        self,
        text: str,
        reference_id: str | None = None,
    ) -> dict:

        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "model": MODEL_NAME,
        }

        payload = {
            "text": text.strip(),
            "format": "mp3",
        }

        if reference_id:
            payload["reference_id"] = reference_id

        start = time.perf_counter()

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=300,
        )

        generation_time = time.perf_counter() - start

        if not response.ok:
            raise RuntimeError(
                f"Fish Audio API error "
                f"{response.status_code}: {response.text}"
            )

        timestamp = int(time.time() * 1000)

        output_path = (
            OUTPUT_DIR / f"fish_s21_{timestamp}.mp3"
        )

        output_path.write_bytes(response.content)

        return {
            "audio_path": str(output_path),
            "output_filename": output_path.name,
            "generation_time": generation_time,
            "model": MODEL_NAME,
            "backend": "Fish Audio API",
            "reference_audio": bool(reference_id),
        }