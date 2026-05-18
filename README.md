# SkyWave Airlines — AI Voice Booking Agent

A full-stack airline booking voice assistant built for **Phonely** with a **FastAPI Python backend**.

## Architecture

```
Caller → Phonely (voice layer) → FastAPI backend (this repo)
                ↑                        ↓
         Speech-to-Text           IATA resolution
         Text-to-Speech           Flight search
         Call flow logic          Booking confirmation
         Knowledge Base (RAG)     SMS / Email sending
         Warm transfers
```

**Phonely** handles: voice, STT/TTS, call routing, knowledge base RAG, transfers
**Python backend** handles: IATA lookup, flight data, booking logic, notifications

---

## Project Structure

```
airline-agent/
├── app/
│   ├── main.py            # FastAPI app — all API endpoints
│   ├── iata.py            # City → IATA code resolver (80+ airports)
│   ├── flights.py         # Mock flight database + search logic
│   ├── notifications.py   # SMS (Twilio) + Email (SendGrid) sender
│   └── knowledge_base.py  # Airline policy data
├── knowledge_base/
│   └── airline_policies.txt   # Upload to Phonely's Knowledge Base
├── phonely_flow/
│   └── call_flow.json     # Complete Phonely flow design (reference)
├── requirements.txt
└── README.md
```

---

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/health` | Health check |
| POST | `/resolve-airport` | City name → IATA code |
| POST | `/search-flights` | Search available flights |
| POST | `/confirm-booking` | Confirm booking + send confirmation |
| POST | `/policy` | Retrieve airline policy from KB |
| GET | `/transfer-info` | Customer support transfer details |

---

## Setup & Run Locally

### 1. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/skywave-airline-agent
cd skywave-airline-agent
pip install -r requirements.txt
```

### 2. Run the server

```bash
uvicorn app.main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` to see the interactive Swagger UI.

### 3. Expose locally for Phonely testing (optional)

Phonely needs a public URL to call your API. Use ngrok:

```bash
ngrok http 8000
# Copy the https://xxxx.ngrok.io URL → use as backend_base_url in Phonely
```

---

## Deploy to Production

### Option A: Railway (recommended — free tier available)

```bash
# Install Railway CLI
npm i -g @railway/cli
railway login
railway init
railway up
```

### Option B: Render

1. Create account at render.com
2. New Web Service → connect your GitHub repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Option C: Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## Phonely Setup

### Step 1 — Create the agent

1. Sign up at [phonely.ai](https://phonely.ai)
2. Create a new agent → name it "SkyWave Airlines Booking Agent"
3. Set the persona (copy from `phonely_flow/call_flow.json` → `agent_settings.persona`)
4. Pick a clear, professional voice

### Step 2 — Upload the Knowledge Base

1. Go to Knowledge Base tab
2. Upload `knowledge_base/airline_policies.txt`
3. Enable RAG — this lets the agent answer policy questions during live calls

### Step 3 — Build the Call Flow

Use `phonely_flow/call_flow.json` as your blueprint. Build these blocks in order:

| Block | Type | Purpose |
|-------|------|---------|
| B01 | Speak | Greeting |
| B02 | Collect | Get departure city |
| B03 | API Request | Resolve departure IATA → `POST /resolve-airport` |
| B04 | Speak | Confirm departure code |
| B05 | Collect | Get destination city |
| B06 | API Request | Resolve destination IATA → `POST /resolve-airport` |
| B07 | Collect | Get travel date |
| B08 | API Request | Search flights → `POST /search-flights` |
| B09 | Speak | Read flight options |
| B10 | Collect | Passenger selects a flight |
| B11 | Collect | Passenger name |
| B12 | Collect | Contact (phone or email) |
| B13 | Speak | Read booking summary |
| B14 | Route | Confirm or cancel |
| B15 | API Request | Confirm booking → `POST /confirm-booking` |
| B16 | Speak | Booking confirmed |
| B17 | Route | Post-booking options |
| B_TRANSFER | Transfer | Warm transfer to 1-800-SKY-WAVE |
| B_END | End Call | Goodbye message |

### Step 4 — Set your backend URL

In every API Request block, set the URL to your deployed backend:
```
https://YOUR_DEPLOYED_URL/resolve-airport
https://YOUR_DEPLOYED_URL/search-flights
https://YOUR_DEPLOYED_URL/confirm-booking
```

### Step 5 — Test

1. Click the **Test** button in Phonely
2. Call the assigned Phonely number
3. Use the edge case scenarios below to test error handling

---

## Test Scenarios

| Scenario | Input | Expected |
|----------|-------|----------|
| Normal booking | LA → New York, future date | Lists 3 flights, confirms booking |
| Unknown city | "Blorbsville" | Error message, asks to retry |
| Invalid date (past) | "January 1, 2020" | Rejects with explanation |
| No flights (404) | Aalborg → Vancouver | No flights message + offer to transfer |
| Transfer request | Say "speak to an agent" | Warm transfer initiated |
| Policy question | "What's your refund policy?" | RAG answer from knowledge base |
| US phone → SMS | Contact: 408-555-1234 | Sends SMS confirmation |
| Non-US → Email | Contact: user@email.com | Sends email confirmation |

---

## Environment Variables (for real SMS/email)

```bash
DEMO_MODE=false              # Set to false to send real messages
TWILIO_ACCOUNT_SID=ACxxxx
TWILIO_AUTH_TOKEN=xxxx
TWILIO_FROM_NUMBER=+1xxxxxxxxxx
SENDGRID_API_KEY=SG.xxxx
FROM_EMAIL=noreply@skywave-airlines.com
```

In demo mode (default), all notifications are logged to the console.

---

## Error Handling

| Error | Cause | Agent Response |
|-------|-------|----------------|
| 404 /resolve-airport | Unknown city/code | Asks caller to retry with full city name |
| 400 /search-flights | Past date or >1yr | Reads the error detail aloud, asks for new date |
| 404 /search-flights | No route (e.g. AAL→YVR) | Offers different route or transfer to support |
| 500 /confirm-booking | System error | Apologizes, transfers to human agent |

---

## Built by

Prerana Ramesh — MS Data Science, SJSU  
[linkedin.com/in/preranaramesh](https://linkedin.com/in/preranaramesh)
