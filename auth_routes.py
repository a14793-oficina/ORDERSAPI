from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def index():
    return { "message": "Auth router begins here"}

@auth_router.post("/register")
async def register(name: str, email:str, password:str):
    #Abrir uma sessao
    Session = sessionmaker(bind=db)
    session = Session()

    #Saber se ja tenho na tabela de utilizadores um utilizador
    #Com este email
    user = session.query(User).filter(User.email==email).first()

    if user: # se ja existe o utilizador
        return { "message": "An user with this email address already exists"}
    else:
        new_user = User(name,email,password)
        session.add(new_user)
        session.commit()
        