from fastapi import FastAPI

app = FastAPI(title="Smart Study AI Assistant API")

@app.get("/")
def root():
    return {"message": "Smart Study AI Assistant backend is running"}

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "fastapi-backend"}
