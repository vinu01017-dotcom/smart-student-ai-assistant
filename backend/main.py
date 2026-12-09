import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq

# backend folder-ல் உள்ள .env ஃபைலை load செய்தல்
load_dotenv()

app = FastAPI(title="Smart Study AI Assistant API")

# React (5173) -> FastAPI (8000) பேசுவதற்கு CORS அனுமதி
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


class StudyRequest(BaseModel):
    question: str
    topic: str = "Java & Software Engineering"


@app.get("/")
def root():
    return {"message": "Smart Study AI Assistant backend is running"}


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "fastapi-backend"}


@app.post("/ask")
def ask_study_assistant(req: StudyRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    try:
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        f"You are an interview-focused tutor for {req.topic}. "
                        "Explain concepts clearly with a simple analogy, a concise code example, "
                        "and 2 common interview questions."
                    ),
                },
                {"role": "user", "content": req.question},
            ],
            temperature=0.5,
            max_tokens=800,
        )
        return {"answer": completion.choices[0].message.content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))