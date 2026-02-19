# AI Restaurant Receptionist Demo

A fully local AI-powered voice restaurant receptionist demo using Fonoster for telephony and FastAPI as the backend.

## Features
- **Local STT**: Powered by `faster-whisper`.
- **Local TTS**: Using `edge-tts` (fast and high quality).
- **Conversation State Machine**: Handles Greeting -> Order Type -> Menu Check -> Order Collection -> Confirmation -> Closing.
- **Order Extraction**: Simple keyword/regex extraction (ready for LLM integration like Ollama).
- **Fonoster Integration**: Designed to handle Fonoster Voice Application webhooks.
- **Database**: Stores call logs and orders in SQLite.

## Project Structure
```
ai-receptionist/
├── app/
│   ├── main.py              # FastAPI app & Webhook handlers
│   ├── services/           
│   │   ├── state_manager.py # Conversation logic
│   │   ├── stt_service.py   # Speech-to-Text
│   │   ├── tts_service.py   # Text-to-Speech
│   │   └── llm_service.py   # Natural Language Processing
│   ├── models/
│   │   └── database.py      # SQLAlchemy models
│   └── core/
│       └── config.py        # Configuration
├── data/                    # SQLite DB & TTS cache
├── Dockerfile
└── docker-compose.yml
```

## Setup & Running

### 1. Configure Fonoster
Ensure your Fonoster instance is running. With the `ngrok` branch, the system can automatically expose itself to the internet.

### 2. Live Demo with ngrok
To make your server live automatically:
1.  Add your [ngrok auth token](https://dashboard.ngrok.com/get-started/your-authtoken) to the `.env` file.
2.  Set `USE_NGROK=true` in `.env`.
3.  Run the app: `uvicorn app.main:app`.
4.  Copy the **Public URL** printed in the console and paste it into Fonoster as your Voice App webhook.

## How it works
1. **Incoming Call**: Fonoster hits `/voice/webhook`.
2. **Greeting**: The AI greets the user and asks for the order.
3. **Gathering**: The system uses Fonoster's `gather` verb to capture speech.
4. **Processing**: Speech is sent back to `/voice/gather`, transcribed (if needed), and processed by the State Manager.
5. **Collection**: The system loops until the user says "that's all".
6. **Closing**: Once confirmed, the order is saved and the call is hung up.

## To-Do / Extensions
- [ ] **Ollama Integration**: Replace simple regex extraction with a local LLM in `llm_service.py`.
- [ ] **Advanced TTS**: Swap `edge-tts` for `coqui-tts` for 100% air-gapped support.
- [ ] **Frontend Dashboard**: View live orders and call logs.
