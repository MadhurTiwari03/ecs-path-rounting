import socket
from fastapi import FastAPI

app = FastAPI(title="App 1")


@app.get("/app1")
@app.get("/app1/")
def root():
    return {
        "app": "Service 1 (Users/Frontend)",
        "task_ip": socket.gethostbyname(socket.gethostname()),
    }


@app.get("/app1/health")
def health():
    return {"status": "healthy"}
