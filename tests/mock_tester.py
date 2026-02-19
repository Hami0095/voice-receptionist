import httpx
import asyncio
import json

BASE_URL = "http://localhost:8000"

async def simulate_call():
    # Use a longer timeout because STT loading can be slow
    async with httpx.AsyncClient(timeout=60.0) as client:
        # 1. Start call
        print("--- Call Started ---")
        payload = {
            "sessionRef": "test-call-123",
            "type": "call.started"
        }
        res = await client.post(f"{BASE_URL}/voice/webhook", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")

        # 2. Say 'yes, I want to order'
        print("User: Yes, I'd like to place an order.")
        payload = {
            "sessionRef": "test-call-123",
            "speechResult": "Yes I'd like to place an order"
        }
        res = await client.post(f"{BASE_URL}/voice/gather", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")

        # 3. Say 'takeaway'
        print("User: Takeaway please.")
        payload = {
            "sessionRef": "test-call-123",
            "speechResult": "takeaway please"
        }
        res = await client.post(f"{BASE_URL}/voice/gather", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")

        # 4. Say 'no I don't have the menu'
        print("User: No I don't.")
        payload = {
            "sessionRef": "test-call-123",
            "speechResult": "no I don't have it"
        }
        res = await client.post(f"{BASE_URL}/voice/gather", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")

        # 5. Order items
        print("User: I want two cheeseburgers and one coke.")
        payload = {
            "sessionRef": "test-call-123",
            "speechResult": "I want two cheeseburgers and one coke"
        }
        res = await client.post(f"{BASE_URL}/voice/gather", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")

        # 6. Say 'that's all'
        print("User: That's all.")
        payload = {
            "sessionRef": "test-call-123",
            "speechResult": "that's all"
        }
        res = await client.post(f"{BASE_URL}/voice/gather", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")

        # 7. Confirm
        print("User: Yes, that's correct.")
        payload = {
            "sessionRef": "test-call-123",
            "speechResult": "yes that is correct"
        }
        res = await client.post(f"{BASE_URL}/voice/gather", json=payload)
        actions = res.json()
        print(f"AI: {actions[0]['text']}")
        
        # Final response check
        if any(a.get("verb") == "hangup" for a in actions):
            print("--- Call Ended (Hangup) ---")

if __name__ == "__main__":
    asyncio.run(simulate_call())
