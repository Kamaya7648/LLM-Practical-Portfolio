"""Google Calendar tools: create an event and check today's schedule."""
import datetime as dt
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from langchain_core.tools import tool

SCOPES = ["https://www.googleapis.com/auth/calendar"]
CREDENTIALS_FILE = "credentials.json"   # downloaded from Google Cloud
TOKEN_FILE = "token.json"               # created automatically after first login
TIMEZONE_NAME = "Asia/Colombo"          # change if you are elsewhere
LOCAL_TZ = dt.timezone(dt.timedelta(hours=5, minutes=30))   # Sri Lanka = UTC+5:30


def get_service():
    """Log in to Google (browser opens the first time) and return the Calendar service."""
    creds = None
    if Path(TOKEN_FILE).exists():
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        Path(TOKEN_FILE).write_text(creds.to_json())
    return build("calendar", "v3", credentials=creds)


@tool
def create_calendar_event(title: str, date: str, start_time: str,
                          duration_minutes: int = 60, description: str = "") -> str:
    """Creates a new event in the user's Google Calendar.
    'title' is the event name. 'date' must be YYYY-MM-DD (for example 2026-11-20).
    'start_time' must be 24-hour HH:MM (for example 14:30).
    'duration_minutes' is the length in minutes (default 60)."""
    try:
        start = dt.datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    except ValueError:
        return "Invalid date or time. Use date YYYY-MM-DD and start_time HH:MM (24-hour)."
    end = start + dt.timedelta(minutes=int(duration_minutes))

    event = {
        "summary": title,
        "description": description,
        "start": {"dateTime": start.isoformat(), "timeZone": TIMEZONE_NAME},
        "end": {"dateTime": end.isoformat(), "timeZone": TIMEZONE_NAME},
    }
    try:
        created = get_service().events().insert(calendarId="primary", body=event).execute()
    except Exception as e:
        return f"Could not create the event: {e}"
    return (f"Event '{title}' created on {date} from {start_time} to "
            f"{end.strftime('%H:%M')}. Link: {created.get('htmlLink')}")


@tool
def get_todays_schedule() -> str:
    """Gets today's events from the user's Google Calendar.
    Use when the user asks about today's schedule, plans, meetings or agenda."""
    today = dt.datetime.now(LOCAL_TZ).replace(hour=0, minute=0, second=0, microsecond=0)
    tomorrow = today + dt.timedelta(days=1)
    try:
        result = get_service().events().list(
            calendarId="primary",
            timeMin=today.isoformat(),
            timeMax=tomorrow.isoformat(),
            singleEvents=True,
            orderBy="startTime",
        ).execute()
    except Exception as e:
        return f"Could not read the calendar: {e}"

    events = result.get("items", [])
    if not events:
        return "You have no events scheduled for today."

    lines = []
    for ev in events:
        start = ev["start"].get("dateTime")
        end = ev["end"].get("dateTime")
        if start:   # timed event
            s = dt.datetime.fromisoformat(start).strftime("%H:%M")
            e = dt.datetime.fromisoformat(end).strftime("%H:%M")
            lines.append(f"{s}-{e}  {ev.get('summary', '(no title)')}")
        else:       # all-day event
            lines.append(f"All day  {ev.get('summary', '(no title)')}")
    return "Today's schedule:\n" + "\n".join(lines)