from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "code": 200,
        "message": "API is running"
    }