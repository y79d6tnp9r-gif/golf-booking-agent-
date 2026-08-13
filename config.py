"""
Central config — everything is loaded from environment variables so no
secrets ever live in code. See .env.example for the full list.
"""
import os

# --- Anthropic (AI qualifier) ---
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-4-6")

# --- Airtable ---
AIRTABLE_API_KEY = os.environ.get("AIRTABLE_API_KEY", "")
AIRTABLE_BASE_ID = os.environ.get("AIRTABLE_BASE_ID", "")
TABLE_CONTACTS = os.environ.get("AIRTABLE_TABLE_CONTACTS", "Contacts")
TABLE_CONVERSATIONS = os.environ.get("AIRTABLE_TABLE_CONVERSATIONS", "Conversations")
TABLE_BOOKINGS = os.environ.get("AIRTABLE_TABLE_BOOKINGS", "Bookings")

# --- Twilio (WhatsApp send/receive) ---
TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "")
TWILIO_WHATSAPP_NUMBER = os.environ.get("TWILIO_WHATSAPP_NUMBER", "")  # e.g. "whatsapp:+14155238886"

# --- Club-specific rules (edit per client) ---
CLUB_NAME = os.environ.get("CLUB_NAME", "The Club")
MAX_GROUPS_PER_SLOT = int(os.environ.get("MAX_GROUPS_PER_SLOT", "4"))
REMINDER_24H_ENABLED = True
REMINDER_2H_ENABLED = True

# --- Google Calendar (tee sheet) ---
GOOGLE_CALENDAR_ID = os.environ.get("GOOGLE_CALENDAR_ID", "")
GOOGLE_SERVICE_ACCOUNT_JSON = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "")  # path to key file
