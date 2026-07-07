# backend/speech/elevenlabs_tts.py

import uuid
from pathlib import Path

from config.settings import settings


def text_to_speech(text: str) -> str:
    if not text:
        return ""

    output_dir = settings.AUDIO_OUTPUT_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid.uuid4().hex}.mp3"
    output_path = output_dir / filename

    if not settings.ELEVENLABS_API_KEY:
        _write_silent_mp3(output_path)
        return f"/audio/{filename}"

    try:
        from elevenlabs.client import ElevenLabs

        client = ElevenLabs(api_key=settings.ELEVENLABS_API_KEY)
        audio_stream = client.text_to_speech.convert(
            text=text,
            voice_id=settings.ELEVENLABS_VOICE_ID,
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128",
        )

        with open(output_path, "wb") as audio_file:
            for chunk in audio_stream:
                audio_file.write(chunk)

        return f"/audio/{filename}"

    except Exception as exc:
        print(f"ElevenLabs TTS error: {exc}")
        _write_silent_mp3(output_path)
        return f"/audio/{filename}"


def _write_silent_mp3(path: Path) -> None:
    """Minimal valid MP3 frame so static serving does not 404."""
    path.write_bytes(
        b"\xff\xfb\x90\x00"
        b"\x00\x00\x00\x00\x00\x00\x00\x00"
        b"\x00\x00\x00\x00\x00\x00\x00\x00"
    )
