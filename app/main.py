"""
SkyWave Airlines - AI Voice Agent Backend
FastAPI service called by Phonely's API Request blocks during live calls.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import random
import string
import re
from datetime import datetime, timedelta
from app.iata import resolve_iata
from app.flights import search_flights
from app.notifications import send_confirmation
from app.knowledge_base import get_policy

app = FastAPI(
    title="SkyWave Airlines Voice Agent API",
    description="Backend API for Phonely voice agent — handles IATA resolution, flight search, booking, and confirmations.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Request / Response Models ──────────────────────────────────────────────────

class IATARequest(BaseModel):
    city_or_code: str  # e.g. "Los Angeles" or "LAX"

class FlightSearchRequest(BaseModel):
    from_code: str      # IATA departure code
    to_code: str        # IATA destination code
    travel_date: str    # ISO format: YYYY-MM-DD

class BookingRequest(BaseModel):
    from_code: str
    to_code: str
    flight_number: str
    airline: str
    departure_time: str
    arrival_time: str
    price: float
    travel_date: str
    passenger_name: str
    contact: str        # US phone → SMS, email → email

class PolicyRequest(BaseModel):
    topic: str          # "refund", "change", "baggage", "cancellation"


# ── Endpoints ──────────────────────────────────────────────────────────────────

@app.get("/health")
def health():
    return {"status": "ok", "service": "SkyWave Airlines Voice Agent API"}


@app.post("/resolve-airport")
def resolve_airport(req: IATARequest):
    """
    Convert a city name or airport name to an IATA code.
    Phonely calls this when the caller says their departure/destination city.
    """
    code = resolve_iata(req.city_or_code)
    if not code:
        raise HTTPException(
            status_code=404,
            detail=f"Could not resolve '{req.city_or_code}' to an IATA airport code. "
                   "Please ask the caller to clarify or spell out the city name."
        )
    return {
        "iata_code": code,
        "input": req.city_or_code,
        "message": f"Resolved to {code}"
    }


@app.post("/search-flights")
def search_flights_endpoint(req: FlightSearchRequest):
    """
    Search for available flights between two airports on a given date.
    Returns list of flights or 404 if none available.
    """
    # Validate date
    try:
        travel_dt = datetime.strptime(req.travel_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid date format. Use YYYY-MM-DD (e.g. 2026-06-15)."
        )

    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    max_date = today + timedelta(days=365)

    if travel_dt < today:
        raise HTTPException(
            status_code=400,
            detail=f"Travel date must be today or in the future. Today is {today.strftime('%B %d, %Y')}."
        )

    if travel_dt > max_date:
        raise HTTPException(
            status_code=400,
            detail=f"Travel date must be within one year from today ({max_date.strftime('%B %d, %Y')})."
        )

    flights = search_flights(req.from_code.upper(), req.to_code.upper(), req.travel_date)

    if not flights:
        raise HTTPException(
            status_code=404,
            detail=f"No flights available from {req.from_code.upper()} to {req.to_code.upper()} "
                   f"on {travel_dt.strftime('%B %d, %Y')}. "
                   "This route may not be serviced. Please try a different route or date."
        )

    return {
        "from_code": req.from_code.upper(),
        "to_code": req.to_code.upper(),
        "travel_date": req.travel_date,
        "flights_found": len(flights),
        "flights": flights
    }


@app.post("/confirm-booking")
def confirm_booking(req: BookingRequest):
    """
    Confirm a flight booking, generate a confirmation number,
    and send confirmation via SMS (US phone) or email.
    """
    # Generate confirmation number
    confirmation_number = "SW" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))

    # Determine contact channel
    is_us_phone = bool(re.match(
        r"^(\+1)?[\s\-\.]?[\(]?[2-9]\d{2}[\)]?[\s\-\.]?\d{3}[\s\-\.]?\d{4}$",
        req.contact.replace(" ", "")
    ))
    channel = "sms" if is_us_phone else "email"

    # Build booking record
    booking = {
        "confirmation_number": confirmation_number,
        "passenger_name": req.passenger_name,
        "contact": req.contact,
        "channel": channel,
        "flight": {
            "airline": req.airline,
            "flight_number": req.flight_number,
            "from_code": req.from_code.upper(),
            "to_code": req.to_code.upper(),
            "departure_time": req.departure_time,
            "arrival_time": req.arrival_time,
            "travel_date": req.travel_date,
            "price": req.price,
        }
    }

    # Send confirmation (SMS or email)
    send_result = send_confirmation(booking)

    return {
        "success": True,
        "confirmation_number": confirmation_number,
        "channel": channel,
        "contact": req.contact,
        "message": f"Booking confirmed! Confirmation {confirmation_number} sent via {channel.upper()} to {req.contact}.",
        "booking": booking,
        "notification_status": send_result
    }


@app.post("/policy")
def get_airline_policy(req: PolicyRequest):
    """
    Return airline policy information from the knowledge base.
    Used when callers ask about refunds, changes, baggage, cancellations.
    """
    policy = get_policy(req.topic.lower())
    if not policy:
        raise HTTPException(
            status_code=404,
            detail=f"No policy found for topic: '{req.topic}'. "
                   "Available topics: refund, change, baggage, cancellation."
        )
    return {
        "topic": req.topic,
        "policy": policy
    }


@app.get("/transfer-info")
def transfer_info():
    """
    Return customer support transfer details.
    Called when caller requests to speak to a human agent.
    """
    return {
        "support_number": "+1-800-759-9283",  # 1-800-SKY-WAVE
        "wait_time_minutes": random.randint(1, 5),
        "hours": "24/7",
        "message": "Transferring you to a SkyWave customer support agent now. Please hold."
    }
