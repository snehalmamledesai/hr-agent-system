from fastapi import FastAPI, UploadFile, File, WebSocket
import pdfplumber

from database import Base, engine, SessionLocal
from models import Candidate
from ats import calculate_ats_score

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)


# -------- PDF TEXT EXTRACTION --------
def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


# -------- HOME --------
@app.get("/")
def home():
    return {"message": "HR Agent System Running"}


# -------- ATS RESUME UPLOAD --------
@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    
    contents = await file.read()

    with open("temp.pdf", "wb") as f:
        f.write(contents)

    resume_text = extract_text("temp.pdf")

    score = calculate_ats_score(resume_text)

    stage = "shortlisted" if score >= 80 else "rejected"

    db = SessionLocal()
    candidate = Candidate(
        name="Test User",
        email="test@example.com",
        resume_text=resume_text,
        ats_score=score,
        stage=stage
    )
    db.add(candidate)
    db.commit()

    return {"score": score, "stage": stage}


# -------- INTERVIEW AGENT (SIMPLE) --------
@app.websocket("/interview")
async def interview(websocket: WebSocket):
    await websocket.accept()

    # Q1
    await websocket.send_text("What is Python?")
    ans1 = await websocket.receive_text()

    # Q2
    await websocket.send_text("What is AI?")
    ans2 = await websocket.receive_text()

    # Q3
    await websocket.send_text("What is API?")
    ans3 = await websocket.receive_text()

    # scoring
    score = 0
    if len(ans1) > 5:
        score += 1
    if len(ans2) > 5:
        score += 1
    if len(ans3) > 5:
        score += 1

    await websocket.send_text(f"Final Score: {score}/3")