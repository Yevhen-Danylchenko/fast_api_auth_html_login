import os
from passlib.context import CryptContext
from Models.models import User

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

os.makedirs("Data", exist_ok=True)

FILE = os.path.join("Data", "users.txt")

user = None

def save_user(name, lastname, email, password):
    global user
    user = User(name, lastname, email, hash_password(password))
    with open(FILE, "a", encoding="utf-8") as f:
        f.write(f"{user.get_info()}\n")

def hash_password(password: str) -> str:

    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

def find_user(email: str):
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            users = f.readlines()
    except FileNotFoundError:
        return None

    for u in users:
        name, lastname, saved_email, saved_password = u.strip().split(", ")
        if saved_email == email:
            return {
                "name": name,
                "lastname": lastname,
                "email": saved_email,
                "password": saved_password
            }
    return None