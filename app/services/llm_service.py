import httpx
import json
from typing import List, Dict, Any, Optional
from app.core.config import settings
import re

class LLMService:
    def __init__(self, base_url: str = "http://localhost:11434/api/generate"):
        self.base_url = base_url

    async def classify_intent(self, text: str) -> str:
        """Classify if the intent is dine-in, takeaway, or other."""
        text = text.lower()
        if any(w in text for w in ["dine in", "eat in", "stay"]):
            return "dine-in"
        if any(w in text for w in ["takeaway", "take away", "to go", "carry out", "delivery"]):
            return "takeaway"
        return "unknown"

    async def extract_order_items(self, text: str) -> List[Dict[str, Any]]:
        """
        Extract items and quantities from text.
        TIP: For production quality, use a local LLM like 'llama3' or 'mistral' 
        running on Ollama (http://localhost:11434).
        
        Example Ollama prompt:
        "Extract food items and their quantities from this text: '{text}'. 
        Return as a JSON list: [{'name': 'item', 'quantity': 1}]."
        """
        # Simple extraction logic for demo:
        items = []
        # Match pattern like "two burgers", "a pizza", "1 coke"
        pattern = r"(\d+|a|an|one|two|three|four|five)\s+([a-zA-Z\s]+)"
        matches = re.finditer(pattern, text.lower())
        
        num_map = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
        
        for match in matches:
            qty_str = match.group(1)
            item_name = match.group(2).strip()
            
            # Stop item name if we hit common filler words
            item_name = re.split(r'\b(and|with|please|also)\b', item_name)[0].strip()
            
            qty = num_map.get(qty_str, 1)
            if qty_str.isdigit():
                qty = int(qty_str)
            
            if item_name:
                items.append({"name": item_name, "quantity": qty})
        
        return items

    async def generate_response(self, prompt: str) -> str:
        """Generate a response using a local LLM (e.g. Ollama)."""
        # In a real local setup, this would call Ollama:
        # try:
        #     async with httpx.AsyncClient() as client:
        #         response = await client.post(
        #             self.base_url,
        #             json={"model": "llama3", "prompt": prompt, "stream": False}
        #         )
        #         return response.json().get("response", "").strip()
        # except:
        #     return "I'm sorry, I'm having trouble thinking right now."
        
        # For the demo, we use procedural response generation in the State Manager.
        return ""

llm_service = LLMService()
