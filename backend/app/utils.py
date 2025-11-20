import os
from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

load_from_env = os.getenv  # alias

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
JWT_SECRET = os.getenv("JWT_SECRET")
JWT_ALGO = os.getenv("JWT_ALGORITHM", "HS256")
JWT_EXP_SECONDS = int(os.getenv("JWT_EXP_SECONDS", "7200"))  # default 2 hours

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_access_token(subject: str) -> str:
    now = datetime.utcnow()
    exp = now + timedelta(seconds=JWT_EXP_SECONDS)
    to_encode = {"sub": subject, "iat": now, "exp": exp}
    token = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGO)
    return token
