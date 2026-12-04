from fastapi import APIRouter, Depends, HTTPException
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from main import CRYPT_CONTEXT
from schemas import UserSchema

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def index():
    return { "message": "Auth router begins here"}

@auth_router.post("/register")
async def register(u: UserSchema, session = Depends(get_session)):
   

    # Saber se ja tenho na tabela de utilizadores um utilizador com este email
    user = session.query(User).filter(User.email==u.email).first()

    if user: # Se ja existe o utilizador
        return {"message": "An user with this email address already exists"}
    else:
        password_crypt = CRYPT_CONTEXT.hash(password)
        new_user = User(u.name,u.email,password_crypt, u.active if u.active is not None else True, u.admin if u.admin is not None else True)
        session.add(new_user)
        session.commit()
        return {"message": "User registered with sucess"}