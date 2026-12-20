
from fastapi import FastAPI, Response
import asyncio
import os
import socket

app = FastAPI(title="Users Service")



@app.get("/health/live")
async def health_live():
    return {"status": "alive"}

@app.get("/health/ready")
async def health_ready():
    return {"status": "ready"}


@app.get("/users/{user_id}")
async def get_user(user_id: int):

    await asyncio.sleep(2)

    return {
        "user_id": user_id,
        "username": f"user-{user_id}",
        "service": "users",
        "hostname": socket.gethostname(),
        "process_id": os.getpid()
    }

import time

@app.get("/users/blocking/{user_id}")
async def get_user_blocking(user_id: int):

    time.sleep(2)

    return {
        "user_id": user_id,
        "service": "users",
        "process_id": os.getpid()
    }

@app.get("/users/threadpool/{user_id}")
def get_user_threadpool(user_id: int):

    time.sleep(2)

    return {
        "user_id": user_id,
        "process_id": os.getpid()
    }
