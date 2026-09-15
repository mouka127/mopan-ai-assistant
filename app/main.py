from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "MOPAN AI Assistant is running"}

@app.get("/api/health")
def health():
    return {"status": "OK"}