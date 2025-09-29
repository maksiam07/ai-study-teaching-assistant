from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, Siam! 🚀 Your AI Study Assistant backend is running."}
