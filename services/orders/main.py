from fastapi import FastAPI
import httpx
# HTTPX is a python library to make HTTP requests.

app = FastAPI(title="Orders Service")

USERS_SERVICE_URL = "http://users:8000"

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/orders/{order_id}")
async def get_order(order_id: int, user_id: int):

    # httpx.AsyncClient() --> client
    # with as --> client will be closed even if error occurs.
    async with httpx.AsyncClient() as client:

        # response is a HTTPX object.
        # API/HTTP query.
        response = await client.get(
            f"{USERS_SERVICE_URL}/users/{user_id}"
        )

        # json: parses HTTP response as JSON and converts it to a Python object (dictionary)
        user = response.json()
        # user is a python dictionary.

    return {
        "order_id": order_id,
        "user": user,
        "service": "orders"
    }
