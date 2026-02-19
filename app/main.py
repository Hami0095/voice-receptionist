from fastapi import FastAPI, Request, BackgroundTasks
from fastapi.responses import JSONResponse
from app.services.state_manager import state_manager, CallState, OrderItem
from app.services.llm_service import llm_service
from app.services.stt_service import stt_service
from app.services.tts_service import tts_service
from app.core.config import settings
import logging
import os

from app.models.database import init_db

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="AI Restaurant Receptionist")

@app.on_event("startup")
async def startup_event():
    init_db()
    logger.info("Database initialized.")
    
    if settings.USE_NGROK:
        from pyngrok import ngrok
        if settings.NGROK_AUTH_TOKEN:
            ngrok.set_auth_token(settings.NGROK_AUTH_TOKEN)
        
        public_url = ngrok.connect(8000).public_url
        logger.info(f"Public URL: {public_url}")
        os.environ["BASE_URL"] = public_url
        print(f"\n🚀 LIVE DEMO READY! \n🔗 Public URL: {public_url}\n")

@app.get("/")
async def root():
    return {"status": "ok", "service": "AI Receptionist"}

@app.post("/voice/webhook")
async def voice_webhook(request: Request):
    """
    Primary webhook for Fonoster Voice Application.
    Expected payload from Fonoster contains session context.
    """
    data = await request.json()
    logger.info(f"Received webhook: {data}")
    
    call_id = data.get("sessionRef", "unknown")
    event_type = data.get("type", "call.started")
    
    # Process the state based on event
    if event_type == "call.started":
        response_text, next_state = state_manager.process_input(call_id, "")
        return generate_fonoster_response(response_text, gather=True)
    
    return JSONResponse(content=[])

@app.post("/voice/gather")
async def handle_gather(request: Request):
    """
    Handles speech result from Fonoster 'gather' verb.
    """
    data = await request.json()
    logger.info(f"Gather result: {data}")
    
    call_id = data.get("sessionRef", "unknown")
    transcript = data.get("speechResult", "")
    
    session = state_manager.get_session(call_id)
    
    # If we are in order collection state, extract items
    if session.state == CallState.ORDER_COLLECTION:
        extracted_items = await llm_service.extract_order_items(transcript)
        new_items = session.items.copy()
        for item_data in extracted_items:
            new_items.append(OrderItem(**item_data))
        state_manager.update_session(call_id, items=new_items)

    response_text, next_state = state_manager.process_input(call_id, transcript)
    
    if next_state == CallState.HANGUP:
        return generate_fonoster_response(response_text, hangup=True)
    
    return generate_fonoster_response(response_text, gather=True)

def generate_fonoster_response(text: str, gather: bool = False, hangup: bool = False):
    """
    Helper to generate Fonoster-compatible action list.
    """
    actions = []
    if text:
        actions.append({
            "verb": "say",
            "text": text
        })
    
    if gather:
        base_url = os.getenv('BASE_URL', 'http://localhost:8000').rstrip('/')
        actions.append({
            "verb": "gather",
            "action": f"{base_url}/voice/gather",
            "inputTypes": ["speech"],
            "timeout": 3000
        })
    
    if hangup:
        actions.append({
            "verb": "hangup"
        })
        
    return JSONResponse(content=actions)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
