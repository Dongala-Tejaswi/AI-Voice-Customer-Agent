# backend/main.py

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn

from config.settings import settings
from middleware.logger import log_requests
from api.routes import router as api_router
from agents.voice_agent import VoiceAgent
from telephony.vapi_webhook import handle_vapi_event

app = FastAPI(
    title=settings.APP_NAME,
    description="Voice AI customer support powered by Vapi",
    version="1.0.0",
)

app.middleware("http")(log_requests)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

AUDIO_DIR = settings.AUDIO_OUTPUT_DIR
AUDIO_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/audio", StaticFiles(directory=str(AUDIO_DIR)), name="audio")

voice_agent = VoiceAgent()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "AI Voice Customer Agent is running",
        "telephony": "vapi",
        "webhook": "/vapi/webhook",
        "docs": "/docs",
    }


@app.post("/chat")
def chat(req: ChatRequest):
    reply = voice_agent.chat(req.message)
    return {"response": reply}


@app.post("/vapi/webhook")
async def vapi_webhook(request: Request):
    """
    Vapi server URL endpoint.

    Handles tool-calls, knowledge-base RAG, assistant-request,
    and logs call lifecycle events (status, transcript, end-of-call).
    """
    import logging
    _logger = logging.getLogger("voice-agent.webhook")

    try:
        body = await request.json()
    except Exception:
        _logger.error("Failed to parse webhook JSON body")
        return {}

    _logger.info("Vapi webhook received: type=%s", body.get("type", "unknown"))
    _logger.debug("Vapi webhook body: %s", body)

    try:
        response = handle_vapi_event(body)
        _logger.info("Vapi webhook response: %s", response)
        return response if response is not None else {}
    except Exception as exc:
        _logger.exception("Error handling Vapi webhook: %s", exc)
        return {}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "voice-agent",
        "telephony": "vapi",
        "vapi_configured": bool(settings.VAPI_API_KEY),
        "assistant_id": settings.VAPI_ASSISTANT_ID or None,
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
