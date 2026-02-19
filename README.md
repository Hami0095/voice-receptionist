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
Ensure your Fonoster instance is running and configured to point its Voice Application webhook to your public URL (or local via ngrok).

### 2. Run with Docker
```bash
docker-compose up --build
```

### 3. Run Locally (without Docker)
1. Install FFmpeg (required for audio processing).
2. Create a virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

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
