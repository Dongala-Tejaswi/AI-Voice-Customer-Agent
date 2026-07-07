 AI-Voice-Customer-Agent
An AI-powered Voice Customer Service Agent that automates customer phone calls using Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), Speech-to-Text (STT), and Text-to-Speech (TTS). The system can answer FAQs, check order status, schedule appointments, and route complex queries to human agents.

Features
📞 AI-powered inbound and outbound phone calls
🎤 Real-time Speech-to-Text using Deepgram
🧠 Intent detection using Groq LLM (Llama 3.3)
📚 Retrieval-Augmented Generation (RAG) using ChromaDB
🔊 Natural voice responses using ElevenLabs TTS
📦 Order status lookup
📅 Appointment booking
❓ FAQ answering
💬 Web-based Streamlit dashboard
🔄 Easily extendable service architecture

Caller
   │
   ▼
Vapi Platform
   │
   ▼
FastAPI Webhook
   │
   ▼
Middleware
   │
   ▼
Voice Agent
   │
   ├──────────────► Intent Router
   │
   ├──────────────► Conversation Memory
   │
   ├──────────────► Order Service
   │
   ├──────────────► Appointment Service
   │
   ├──────────────► FAQ Service
   │
   ├──────────────► Groq LLM
   │
   ├──────────────► ChromaDB (RAG)
   │
   ├──────────────► Deepgram STT
   │
   └──────────────► ElevenLabs TTS
   <img width="1920" height="917" alt="image" src="https://github.com/user-attachments/assets/e1805cb3-d248-4abb-99da-533baf04e820" />
  <img width="1920" height="909" alt="image" src="https://github.com/user-attachments/assets/146fc58c-765c-4912-a656-1f5290e7c5a3" />
 <img width="5616" height="4686" alt="deepseek_mermaid_20260707_d6fef9" src="https://github.com/user-attachments/assets/23031547-4528-42a7-9c5a-03436849c7bc" />
 <img width="6052" height="4933" alt="deepseek_mermaid_20260707_3b3959" src="https://github.com/user-attachments/assets/61803bda-f661-4bc6-b2bc-da698562c303" />

Tech stack
FastAPI + Uvicorn ASGI server; Groq (llama-3.3-70b-versatile) for LLM; Deepgram SDK for STT; ElevenLabs for TTS; Vapi telephony platform with optional Twilio BYO-SIP; SQLAlchemy with SQLite for relational persistence; ChromaDB (local vector store) + sentence-transformers for RAG; Pydantic Settings for env-driven configuration.

backend:python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
frontend: python -m streamlit run app.py
