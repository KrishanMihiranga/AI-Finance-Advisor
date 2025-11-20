from fastapi import FastAPI

app = FastAPI(title="AI Finance Advisor")

@app.get('/')
def read_root():
    return {"Welcome to Ai FInance Advisor"}