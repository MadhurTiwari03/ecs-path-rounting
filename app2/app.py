import socket
from fastapi import FastAPI

app = FastAPI(title="App 2")


@app.get("/app2")
@app.get("/app2/")
def root():
    return {
       "app": "Service 2 (Users/Frontend)"
    }


@app.get("/app2/health")
def health():
    return {"status": "healthy"}