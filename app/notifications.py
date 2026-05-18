"""
Notification Module
Sends booking confirmations via SMS (Twilio) or Email (SendGrid).
In demo mode, logs to console instead of sending real messages.
Set DEMO_MODE=False and configure env vars to send real notifications.
"""

import os
import logging

logger = logging.getLogger(__name__)

# Set to False and configure env vars to send real messages
DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN  = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER", "+15005550006")  # Twilio test number

SENDGRID_API_KEY   = os.getenv("SENDGRID_API_KEY", "")
FROM_EMAIL         = os.getenv("FROM_EMAIL", "noreply@skywave-airlines.com")


def send_confirmation(booking: dict) -> dict:
    """
    Send booking confirmation via SMS or email based on contact type.
    Returns status dict.
    """
    channel = booking.get("channel", "email")

    if channel == "sms":
        return _send_sms(booking)
    else:
        return _send_email(booking)


def _format_sms_body(booking: dict) -> str:
    f = booking["flight"]
    return (
        f"SkyWave Airlines Confirmation\n"
        f"Booking: {booking['confirmation_number']}\n"
        f"Passenger: {booking['passenger_name']}\n"
        f"Flight: {f['airline']} {f['flight_number']}\n"
        f"{f['from_code']} {f['departure_time']} → {f['to_code']} {f['arrival_time']}\n"
        f"Date: {f['travel_date']}\n"
        f"Price: ${f['price']}\n"
        f"Have a great flight!"
    )


def _format_email_body(booking: dict) -> str:
    f = booking["flight"]
    return f"""
<!DOCTYPE html>
<html>
<body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
  <h2 style="color: #0C447C;">✈️ SkyWave Airlines — Booking Confirmation</h2>
  <div style="background: #E1F5EE; border-left: 4px solid #1D9E75; padding: 16px; border-radius: 6px; margin: 16px 0;">
    <h3 style="margin: 0; color: #085041;">Confirmation: {booking['confirmation_number']}</h3>
  </div>
  <table style="width: 100%; border-collapse: collapse; font-size: 15px;">
    <tr><td style="padding: 8px 0; color: #666;">Passenger</td><td><strong>{booking['passenger_name']}</strong></td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Airline</td><td>{f['airline']}</td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Flight</td><td>{f['flight_number']}</td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Route</td><td>{f['from_code']} → {f['to_code']}</td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Departure</td><td>{f['departure_time']}</td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Arrival</td><td>{f['arrival_time']}</td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Date</td><td>{f['travel_date']}</td></tr>
    <tr><td style="padding: 8px 0; color: #666;">Price</td><td><strong>${f['price']}</strong></td></tr>
  </table>
  <p style="color: #666; font-size: 13px; margin-top: 24px;">
    For changes or cancellations, call 1-800-SKY-WAVE (1-800-759-9283) or visit skywave-airlines.com.<br>
    This is an automated message from SkyWave Airlines.
  </p>
</body>
</html>
"""


def _send_sms(booking: dict) -> dict:
    body = _format_sms_body(booking)

    if DEMO_MODE:
        logger.info(f"[DEMO SMS] To: {booking['contact']}\n{body}")
        return {"status": "demo", "channel": "sms", "to": booking["contact"], "message": "SMS logged (demo mode)"}

    try:
        from twilio.rest import Client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=body,
            from_=TWILIO_FROM_NUMBER,
            to=booking["contact"]
        )
        return {"status": "sent", "channel": "sms", "to": booking["contact"], "sid": message.sid}
    except ImportError:
        logger.warning("Twilio not installed. Run: pip install twilio")
        return {"status": "error", "channel": "sms", "error": "Twilio library not installed"}
    except Exception as e:
        logger.error(f"SMS send failed: {e}")
        return {"status": "error", "channel": "sms", "error": str(e)}


def _send_email(booking: dict) -> dict:
    subject = f"SkyWave Airlines — Booking Confirmation {booking['confirmation_number']}"
    html_body = _format_email_body(booking)

    if DEMO_MODE:
        logger.info(f"[DEMO EMAIL] To: {booking['contact']} | Subject: {subject}")
        return {"status": "demo", "channel": "email", "to": booking["contact"], "message": "Email logged (demo mode)"}

    try:
        from sendgrid import SendGridAPIClient
        from sendgrid.helpers.mail import Mail
        message = Mail(
            from_email=FROM_EMAIL,
            to_emails=booking["contact"],
            subject=subject,
            html_content=html_body
        )
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)
        return {"status": "sent", "channel": "email", "to": booking["contact"], "http_status": response.status_code}
    except ImportError:
        logger.warning("SendGrid not installed. Run: pip install sendgrid")
        return {"status": "error", "channel": "email", "error": "SendGrid library not installed"}
    except Exception as e:
        logger.error(f"Email send failed: {e}")
        return {"status": "error", "channel": "email", "error": str(e)}
