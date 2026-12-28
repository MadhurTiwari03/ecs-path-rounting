import socket
from fastapi import FastAPI

app = FastAPI(title="App 1")


@app.get("/app1")
@app.get("/app1/")
def root():
    return {
       "app": "Service 2 (Users/Frontend)",
    }


@app.get("/app2/health")
def health():
    return {"status": "healthy"}