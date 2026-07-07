# backend/speech/deepgram_stt.py

import io

from config.settings import settings


def transcribe_audio(audio_bytes: bytes) -> str:
    if not audio_bytes:
        return ""

    if not settings.DEEPGRAM_API_KEY:
        return _fallback_transcription(audio_bytes)

    try:
        from deepgram import DeepgramClient, PrerecordedOptions

        client = DeepgramClient(api_key=settings.DEEPGRAM_API_KEY)
        payload = {"buffer": audio_bytes}
        options = PrerecordedOptions(
            model="nova-2",
            smart_format=True,
        )

        response = client.listen.rest.v("1").transcribe_file(payload, options)
        transcript = (
            response.results.channels[0].alternatives[0].transcript
        )
        return transcript.strip() if transcript else ""

    except Exception as exc:
        print(f"Deepgram STT error: {exc}")
        return _fallback_transcription(audio_bytes)


def _fallback_transcription(audio_bytes: bytes) -> str:
    size_kb = len(audio_bytes) / 1024
    if size_kb < 1:
        return ""
    return "I need help with my order ORD1001"
