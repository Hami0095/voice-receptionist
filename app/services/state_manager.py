from enum import Enum
from pydantic import BaseModel
from typing import List, Dict, Optional, Tuple
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)

class CallState(Enum):
    INIT = "init"
    GREETING = "greeting"
    ORDER_TYPE = "order_type"
    MENU_CHECK = "menu_check"
    ORDER_COLLECTION = "order_collection"
    CONFIRMATION = "confirmation"
    CLOSING = "closing"
    HANGUP = "hangup"

class OrderItem(BaseModel):
    name: str
    quantity: int = 1

class CallSession(BaseModel):
    call_id: str
    state: CallState = CallState.INIT
    order_type: Optional[str] = None
    items: List[OrderItem] = []
    last_transcript: str = ""
    is_completed: bool = False

class StateManager:
    def __init__(self):
        self.sessions: Dict[str, CallSession] = {}

    def get_session(self, call_id: str) -> CallSession:
        if call_id not in self.sessions:
            self.sessions[call_id] = CallSession(call_id=call_id)
        return self.sessions[call_id]

    def update_session(self, call_id: str, **kwargs):
        session = self.get_session(call_id)
        for key, value in kwargs.items():
            if hasattr(session, key):
                setattr(session, key, value)
        return session

    def process_input(self, call_id: str, transcript: str) -> Tuple[str, CallState]:
        """Processes user input and returns (response_text, current_state)"""
        session = self.get_session(call_id)
        session.last_transcript = transcript
        
        response_text = ""

        if session.state == CallState.INIT:
            response_text = f"Hello, thank you for calling {settings.RESTAURANT_NAME}, I am your AI receptionist. Would you like to place an order today?"
            session.state = CallState.GREETING
        
        elif session.state == CallState.GREETING:
            if any(w in transcript.lower() for w in ["yes", "yeah", "sure", "i want to", "place an order"]):
                response_text = "Great! Is this order for dine-in or takeaway?"
                session.state = CallState.ORDER_TYPE
            else:
                response_text = "I'm sorry, I am specifically here to help with food orders. Would you like to place one?"
        
        elif session.state == CallState.ORDER_TYPE:
            if "dine" in transcript.lower():
                session.order_type = "dine-in"
                response_text = "Dine-in, got it. Do you already have the menu or should I help you list the items?"
                session.state = CallState.MENU_CHECK
            elif any(w in transcript.lower() for w in ["takeaway", "take away", "to go", "delivery"]):
                session.order_type = "takeaway"
                response_text = "Takeaway, noted. Do you already have the menu or should I help you list the items?"
                session.state = CallState.MENU_CHECK
            else:
                response_text = "Please specify if it's for dine-in or takeaway."

        elif session.state == CallState.MENU_CHECK:
            response_text = "Please state your food items one by one. Say 'that's all' when you are finished."
            session.state = CallState.ORDER_COLLECTION

        elif session.state == CallState.ORDER_COLLECTION:
            if any(w in transcript.lower() for w in ["that's all", "done", "finish", "no more", "that is all"]):
                if not session.items:
                    response_text = "It seems you haven't ordered anything yet. What would you like to have?"
                else:
                    item_counts = {}
                    for item in session.items:
                        item_counts[item.name] = item_counts.get(item.name, 0) + item.quantity
                    
                    order_summary = " and ".join([f"{qty} {name}" for name, qty in item_counts.items()])
                    response_text = f"You ordered {order_summary}. Is that correct?"
                    session.state = CallState.CONFIRMATION
            else:
                response_text = "Got it! Any other items?"

        elif session.state == CallState.CONFIRMATION:
            if any(w in transcript.lower() for w in ["yes", "correct", "yep", "that is right"]):
                response_text = f"Thank you! Your order has been placed successfully and will be prepared shortly. Have a great day!"
                session.state = CallState.CLOSING
            elif any(w in transcript.lower() for w in ["no", "incorrect", "change", "wrong"]):
                response_text = "I'm sorry, let's try again. What items would you like to add or change?"
                session.items = []
                session.state = CallState.ORDER_COLLECTION
            else:
                response_text = "Is that order correct? Please say yes or no."

        elif session.state == CallState.CLOSING:
            response_text = "" 
            session.state = CallState.HANGUP

        return response_text, session.state

state_manager = StateManager()
