from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from database import Base, engine, SessionLocal
from models import Lead
from sheets import save_to_sheet
from whatsapp import send_whatsapp

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/submit")
async def submit(
    name: str = Form(...),
    phone: str = Form(...),
    email: str = Form(...)
):
    db = SessionLocal()

    try:
        lead = Lead(
            name=name,
            phone=phone,
            email=email
        )

        db.add(lead)
        db.commit()

        save_to_sheet(name, phone, email)

        send_whatsapp(name, phone, email)

        return {
            "message": "Lead Saved Successfully"
        }

    except Exception as e:
        db.rollback()
        return JSONResponse(
            status_code=500,
            content={"message": f"Error saving lead: {str(e)}"}
        )

    finally:
        db.close()