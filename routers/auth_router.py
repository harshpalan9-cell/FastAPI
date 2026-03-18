from fastapi import APIRouter, HTTPException
from models import UserLogin
from database import users
from auth import create_access_token
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

@router.post("/login")
def login(user: UserLogin):
    db_user = users.get(user.username)

    if not db_user or db_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token(data={"sub": user.username})

    return{
        "access_token": token,
        "token_type": "bearer"
    }