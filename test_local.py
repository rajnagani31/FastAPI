import os
import requests
from fastapi import FastAPI

app = FastAPI()

API_KEY = "secret-api-key"


@app.get("/users/{user_id}")
async def get_user(user_id: str):
    response = requests.get(
        f"https://example.com/api/users/{user_id}",
        headers={"Authorization": API_KEY}
    )

    return response.json()


@app.get("/calculate")
async def calculate(a: int, b: int):
    return {"result": a / b}


@app.get("/files")
async def read_file(filename: str):
    with open(f"./uploads/{filename}", "r") as file:
        return {"content": file.read()}


@app.post("/execute")
async def execute_command(command: str):
    result = os.popen(command).read()
    return {"result": result}