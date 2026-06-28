from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re

app = FastAPI()

users = {}

class User(BaseModel):
    username: str
    password: str

def validate_password(password):

    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[_@$!%*?&])[A-Za-z\d_@$!%*?&]{8,}$'

    return re.match(pattern, password)

@app.post("/register")
def register(user: User):

    if not validate_password(user.password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain uppercase, lowercase, number, special character and minimum 8 characters."
        )

    users[user.username] = user.password

    return {"message":"User Registered Successfully"}

@app.post("/login")
def login(user: User):

    if user.username not in users:
        raise HTTPException(status_code=404, detail="User Not Found")

    if users[user.username] != user.password:
        raise HTTPException(status_code=401, detail="Wrong Password")

    return {
        "message":"Login Successful"
    }
