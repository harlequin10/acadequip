from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):
    email: EmailStr
    password: str
    fullname: str | None = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str
