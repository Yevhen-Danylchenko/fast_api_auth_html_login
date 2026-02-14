from fastapi import APIRouter, HTTPException, Form, Depends
from Models.models import User
from Services.services import save_user, hash_password, verify_password, find_user

router = APIRouter()

user = None

@router.get("/register")
def get_name():
    if user:
        return {"info": user.get_info()}
    return {"msg": "No user registered"}

@router.post("/register")
def register(name: str = Form(...), lastname: str = Form(...), email: str = Form(...), password: str = Form(...)):
    save_user(name, lastname, email, password)
    return {"msg": "User registered successfully"}

@router.get("/login")
def login_get():
    if user:
        return {"info": user.get_info()}
    return {"msg": "No user logged in"}

@router.post("/login")
def login_post(email: str = Form(...), password: str = Form(...)):
    user = find_user(email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"msg": "OK"}