from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel

app = FastAPI()

# ---------- CHATBOT ----------
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "HR Agent System Running"}

@app.post("/chat")
def chat(req: ChatRequest):
    msg = req.message.lower()

    if "python" in msg:
        reply = "Python is used in AI, web development, and data science."

    elif "resume" in msg:
        reply = "Upload your resume using /upload-resume endpoint."

    elif "interview" in msg:
        reply = "Prepare HR questions, projects, and technical basics."

    else:
        reply = "Ask me about Python, resume, interview, or AI."

    return {"reply": reply}


# ---------- RESUME UPLOAD ----------
@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode(errors="ignore").lower()

    keywords = ["python", "ai", "data", "machine learning", "fastapi"]

    score = 0
    matched = []

    for k in keywords:
        if k in text:
            score += 20
            matched.append(k)

    return {
        "filename": file.filename,
        "ats_score": score,
        "matched_keywords": matched
    }