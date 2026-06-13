import os

from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
from dotenv import load_dotenv

load_dotenv()


def _get_client():
    """Create a fresh Twilio client."""
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    if (
        not account_sid
        or not auth_token
        or "YOUR_" in account_sid
        or "YOUR_" in auth_token
    ):
        raise ValueError(
            "Twilio credentials are missing or still set to placeholder "
            "values. Update TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN in .env"
        )
    return Client(account_sid, auth_token)


def send_whatsapp(name, phone, email):
    try:
        client = _get_client()
        from_number = os.getenv("TWILIO_WHATSAPP_NUMBER")
        target = os.getenv("TARGET_NUMBER")

        if not from_number or not target:
            raise ValueError(
                "TWILIO_WHATSAPP_NUMBER or TARGET_NUMBER is missing from .env"
            )

        message = client.messages.create(
            body=(
                f"New Lead Received\n\n"
                f"Name: {name}\n"
                f"Phone: {phone}\n"
                f"Email: {email}"
            ),
            from_=from_number,
            to=target,
        )
        print(f"WhatsApp message sent! SID: {message.sid}")
    except TwilioRestException as e:
        print(f"Twilio API Error: {e.status} - {e.msg}")
        raise
    except Exception as e:
        print(f"WhatsApp Error: {e}")
        raise
