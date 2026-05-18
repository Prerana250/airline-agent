"""
Airline Knowledge Base
Stores policy information retrieved by the voice agent during calls.
Used for the BONUS: Knowledge Base requirement.
"""

POLICIES = {
    "refund": {
        "title": "Refund Policy",
        "summary": "Fully refundable within 24 hours of booking. After that, flexible fares get a refund minus a $75 fee, standard fares receive travel credit, and basic economy is non-refundable.",
        "full_text": """
SkyWave Airlines Refund Policy:

1. 24-Hour Grace Period: All tickets are fully refundable within 24 hours of booking at no charge, regardless of fare type.

2. Flexible Fares (after 24 hours): Eligible for a full refund minus a $75 processing fee. Refund returned to original payment method within 7–10 business days.

3. Standard Fares (after 24 hours): Non-refundable for cash. A travel credit equal to the ticket value (minus $75 fee) will be issued, valid for 12 months from the original booking date.

4. Basic Economy Fares: Non-refundable and non-changeable after the 24-hour window closes.

5. Involuntary Cancellations: If SkyWave cancels your flight, you are entitled to a full refund regardless of fare type, with no fees.

6. How to Request: Call 1-800-SKY-WAVE, visit skywave-airlines.com/refunds, or speak with an agent at the airport.
        """.strip()
    },

    "change": {
        "title": "Flight Change Policy",
        "summary": "Same-day changes are free on SkyWave flights. After booking, flexible fares change for free, standard fares pay $50 plus any fare difference, and basic economy cannot be changed.",
        "full_text": """
SkyWave Airlines Flight Change Policy:

1. Same-Day Changes: Free for all passengers on SkyWave-operated flights, subject to availability. Changes must be made at least 2 hours before original departure.

2. Flexible Fares: Changes permitted at any time before departure at no charge. Only fare difference applies if the new flight is more expensive.

3. Standard Fares: A $50 change fee applies plus any fare difference. Changes must be made more than 2 hours before departure.

4. Basic Economy: Changes are not permitted. You must cancel and rebook (subject to refund policy).

5. Same-Day Standby: Available for $25 on Standard fares, free on Flexible fares.

6. How to Change: Use the SkyWave app, skywave-airlines.com/manage, or call 1-800-SKY-WAVE.
        """.strip()
    },

    "baggage": {
        "title": "Baggage Policy",
        "summary": "One carry-on and one personal item are always free. First checked bag is $35, second is $45. Overweight bags over 50 lbs cost an extra $100.",
        "full_text": """
SkyWave Airlines Baggage Policy:

Carry-On Allowance (all fares):
- 1 carry-on bag: max 22" x 14" x 9", up to 22 lbs — FREE
- 1 personal item (purse, laptop bag): max 18" x 14" x 8" — FREE

Checked Baggage Fees:
- 1st checked bag: $35 (domestic), $45 (international)
- 2nd checked bag: $45 (domestic), $65 (international)
- 3rd+ bags: $150 per bag

Oversize / Overweight:
- 51–70 lbs: $100 additional fee
- 71–100 lbs: $200 additional fee
- Over 100 lbs: not accepted as checked baggage

Special Items: Sports equipment and musical instruments follow special guidelines — visit skywave-airlines.com/baggage for details.

Elite members (Silver, Gold, Platinum) receive 1 or 2 free checked bags depending on status.
        """.strip()
    },

    "cancellation": {
        "title": "Cancellation Policy",
        "summary": "Cancel within 24 hours for a full refund. After that, cancellation rules depend on your fare type — flexible fares get a refund minus $75, standard fares get travel credit.",
        "full_text": """
SkyWave Airlines Cancellation Policy:

1. Within 24 Hours of Booking: Full refund to original payment method, no questions asked.

2. Flexible Fares (after 24 hours): Cancel anytime before departure. Receive a refund minus a $75 cancellation fee.

3. Standard Fares (after 24 hours): Cancel up to 2 hours before departure. Receive travel credit (valid 12 months) minus $75 fee.

4. Basic Economy: Non-cancellable after the 24-hour window. No refund or credit issued.

5. No-Show Policy: If you do not cancel before departure, the ticket value is forfeited for all fare types.

6. How to Cancel: SkyWave app, skywave-airlines.com/manage, or 1-800-SKY-WAVE.
        """.strip()
    },

    "delays": {
        "title": "Flight Delay & Disruption Policy",
        "summary": "For delays over 3 hours caused by SkyWave, we provide meal vouchers and rebooking at no cost. Overnight delays include hotel accommodation.",
        "full_text": """
SkyWave Airlines Delay & Disruption Policy:

Controllable Delays (mechanical, crew, etc.):
- 3+ hour delay: Complimentary meal voucher ($15 value)
- 4+ hour delay: Option to rebook on next available SkyWave flight at no charge
- Overnight delay: Hotel accommodation and ground transport provided

Uncontrollable Delays (weather, ATC, etc.):
- Rebooking at no charge on next available flight
- Meal vouchers at airline discretion
- No hotel accommodation provided (travel insurance recommended)

Your Rights:
- If your flight is cancelled, you may request a full refund regardless of fare type
- If you are involuntarily bumped due to overselling, you are entitled to compensation per DOT regulations
        """.strip()
    }
}

# Aliases for common caller phrasings
ALIASES = {
    "money back": "refund",
    "get my money back": "refund",
    "ticket refund": "refund",
    "cancel": "cancellation",
    "cancellation": "cancellation",
    "modify": "change",
    "reschedule": "change",
    "flight change": "change",
    "change flight": "change",
    "luggage": "baggage",
    "bags": "baggage",
    "suitcase": "baggage",
    "carry on": "baggage",
    "delay": "delays",
    "delayed": "delays",
    "disruption": "delays",
    "late flight": "delays",
}


def get_policy(topic: str) -> dict | None:
    """
    Retrieve policy by topic name or alias.
    Returns the full policy dict or None if not found.
    """
    # Normalize via aliases
    resolved = ALIASES.get(topic, topic)
    return POLICIES.get(resolved)


def list_topics() -> list[str]:
    """Return all available policy topics."""
    return list(POLICIES.keys())
