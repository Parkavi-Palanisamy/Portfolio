from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from datetime import datetime
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("portfolio")

app = FastAPI(title="Parkavi P - Portfolio API")

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
ASSETS_DIR = BASE_DIR / "assets"

(ASSETS_DIR / "images").mkdir(parents=True, exist_ok=True)
(ASSETS_DIR / "resume").mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")
app.mount("/assets", StaticFiles(directory=str(ASSETS_DIR)), name="assets")

messages_store = []


class ContactMessage(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=5, max_length=120)
    subject: str = Field(..., min_length=2, max_length=150)
    message: str = Field(..., min_length=5, max_length=2000)


@app.get("/")
async def serve_index():
    index_file = FRONTEND_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail=f"Missing {index_file}")
    return FileResponse(index_file)


@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "frontend_exists": FRONTEND_DIR.exists(),
        "css_exists": (FRONTEND_DIR / "styles.css").exists(),
        "timestamp": datetime.utcnow().isoformat(),
    }


@app.post("/api/contact")
async def submit_contact(payload: ContactMessage):
    if "@" not in payload.email or "." not in payload.email:
        raise HTTPException(status_code=400, detail="Please enter a valid email address.")

    entry = {
        "name": payload.name.strip(),
        "email": payload.email.strip(),
        "subject": payload.subject.strip(),
        "message": payload.message.strip(),
        "received_at": datetime.utcnow().isoformat(),
    }
    messages_store.append(entry)
    logger.info("New contact message from %s (%s): %s", entry["name"], entry["email"], entry["subject"])

    return {
        "status": "success",
        "message": f"Thank you, {entry['name']}! Your message has been received.",
    }