import gspread

from datetime import datetime

from oauth2client.service_account import (
    ServiceAccountCredentials
)

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]


def _get_sheet():
    """Connect to Google Sheets and return the worksheet."""
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json",
        scope
    )
    client = gspread.authorize(creds)
    return client.open("Leads").sheet1


def save_to_sheet(name, phone, email):
    try:
        print("Attempting to save...")
        sheet = _get_sheet()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sheet.append_row([timestamp, name, phone, email])
        print("Saved!")
    except gspread.exceptions.APIError as e:
        print("Google Sheets API Error:", e)
        raise
    except FileNotFoundError:
        print("Error: credentials.json not found")
        raise
    except Exception as e:
        print("Google Sheets Error:", e)
        raise