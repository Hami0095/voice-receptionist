import httpx
import asyncio

async def main():
    async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
        sid = "python-test-1"
        
        print("Starting call...")
        r = await client.post("/voice/webhook", json={"sessionRef": sid, "type": "call.started"})
        print(f"AI: {r.json()[0]['text']}")
        
        print("User: Yes takeaway")
        r = await client.post("/voice/gather", json={"sessionRef": sid, "speechResult": "yes takeaway"})
        print(f"AI: {r.json()[0]['text']}")
        
        print("User: I have the menu")
        r = await client.post("/voice/gather", json={"sessionRef": sid, "speechResult": "i have the menu"})
        print(f"AI: {r.json()[0]['text']}")
        
        print("User: two burgers and one soda")
        r = await client.post("/voice/gather", json={"sessionRef": sid, "speechResult": "two burgers and one soda"})
        print(f"AI: {r.json()[0]['text']}")
        
        print("User: that's all")
        r = await client.post("/voice/gather", json={"sessionRef": sid, "speechResult": "that is all"})
        print(f"AI: {r.json()[0]['text']}")
        
        print("User: yes")
        r = await client.post("/voice/gather", json={"sessionRef": sid, "speechResult": "yes"})
        print(f"AI: {r.json()[0]['text']}")

if __name__ == "__main__":
    asyncio.run(main())
