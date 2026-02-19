# AI Restaurant Receptionist: Client Demo Guide

This guide outlines how to perform a professional, end-to-end demo of the AI Voice Receptionist.

---

## 1. Preparation (The Setup)

To show the system working "in the wild," you must expose your local FastAPI server to the internet so Fonoster can send it webhooks.

### A. Expose your Local Server
1.  Download and install [ngrok](https://ngrok.com/).
2.  In a new terminal, run:
    ```bash
    ngrok http 8000
    ```
3.  **Copy the Forwarding URL** (e.g., `https://a1b2-c3d4.ngrok-free.app`).

### B. Configure Fonoster
1.  Log into your Fonoster Dashboard or use the CLI.
2.  Update your **Voice Application** webhook URL:
    *   **Main Webhook**: `https://[YOUR_NGROK_URL]/voice/webhook`
3.  Ensure your Fonoster Number is correctly routed to this application.

### C. Start the Backend
```bash
$env:PYTHONPATH="."
uvicorn app.main:app --reload
```

---

## 2. The Live Demo (Call Scenario)

Perform the following steps while the client is watching:

1.  **The Call**: Dial your Fonoster number from your phone.
2.  **Greeting**: The AI will say: *"Hello, thank you for calling Gourmet Express... Would you like to place an order today?"*
3.  **Initiation**: Say: *"Yes, I'd like to place an order."*
4.  **Classification**: The AI will ask if it's for **dine-in or takeaway**. Say: *"Takeaway, please."*
5.  **Ordering**: When prompted for items, say: *"I want one large pepperoni pizza and two cokes."*
6.  **Conclusion**: Say: *"That is all."*
7.  **Confirmation**: The AI will repeat: *"You ordered 1 large pepperoni pizza and 2 cokes. Is that correct?"* Say: *"Yes."*
8.  **Closing**: The AI will thank you and **automatically hang up**.

---

## 3. The "Technical Wow" Factors

While performing the demo, highlight these technical advantages:

*   **Zero Latency**: Point out how quickly the system responds (thanks to `faster-whisper` and local execution).
*   **Cost Efficiency**: Mention that since STT (Speech-to-Text) and TTS (Text-to-Speech) are running locally/locally-sourced, there are **no per-minute cloud API costs** for transcription.
*   **Privacy**: Explain that the audio data stays within the system's control rather than being sent to generic third-party cloud providers.
*   **Stateful Memory**: Show the client that the system "remembers" the order throughout the call.

---

## 4. Behind the Scenes (Post-Call)

After the call, show the client the data that was captured:

1.  **Database Inspection**: Open `./data/receptionist.db` (using a tool like SQLite Browser) and show:
    *   The `call_logs` table (with the transcript).
    *   The `orders` table (with the structured JSON of items).
2.  **Terminal Logs**: Show the real-time processing logs in your terminal to demonstrate the intent classification and item extraction logic.

---

## 5. Fail-Safe (If No Phone Line Available)

If you cannot place a real call due to network/SIM issues:
Run the internal simulation tool:
```bash
python tests/mock_tester.py
```
This demonstrates the full conversational logic, state transitions, and item extraction in the terminal, proving the "brain" of the system is fully functional.
