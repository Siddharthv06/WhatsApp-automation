# WhatsApp Lead Automation System

A server-based lead automation system built using **FastAPI**, **SQLite**, **Google Sheets API**, and **Twilio WhatsApp API**.

When a user submits a lead form, the application automatically:

* Stores the lead in a SQLite database
* Saves the lead to Google Sheets
* Sends a WhatsApp notification with lead details

## Features

* Lead capture form
* SQLite database storage
* Google Sheets integration
* WhatsApp notifications using Twilio
* Timestamp tracking
* FastAPI backend
* Simple and lightweight UI

## Tech Stack

### Backend

* FastAPI
* SQLAlchemy
* SQLite

### Integrations

* Google Sheets API
* Twilio WhatsApp API

### Frontend

* HTML
* CSS
* Jinja2 Templates

---

## Project Workflow

User submits lead form

↓

FastAPI Backend

↓

SQLite Database

↓

Google Sheets

↓

WhatsApp Notification

---

## Project Structure

```text
whatsapp-automation/
│
├── app.py
├── database.py
├── models.py
├── sheets.py
├── whatsapp.py
├── requirements.txt
├── .env
├── credentials.json
├── leads.db
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
```

## Screenshots

### Lead Form

![Lead Form](screenshots/form.png)

### Google Sheets Integration

![Google Sheets](screenshots/google-sheet.png)

### WhatsApp Notification

![WhatsApp Notification](screenshots/whatsapp-message.png)

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/whatsapp-lead-automation.git

cd whatsapp-lead-automation
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
TWILIO_ACCOUNT_SID=YOUR_SID

TWILIO_AUTH_TOKEN=YOUR_TOKEN

TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

TARGET_NUMBER=whatsapp:+91XXXXXXXXXX
```

### Add Google Credentials

Download your Google Service Account credentials and save them as:

```text
credentials.json
```

Share your Google Sheet with the Service Account email.

### Run Application

```bash
uvicorn app:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## Example WhatsApp Notification

```text
New Lead Received

Name: John Doe
Phone: 9876543210
Email: john@example.com
```

---

## Future Improvements

* Admin Dashboard
* Lead Search & Filtering
* Email Notifications
* WhatsApp Templates
* Cloud Deployment
* CRM Integration

---

## Author

Siddharth Vishwakarma

Built as a Workflow Automation and Lead Management project using FastAPI, Google Sheets, and Twilio WhatsApp API.
