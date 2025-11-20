from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError

from app.schemas import UserRegister, UserLogin
from app.database import users_collection
from app.utils import hash_password, verify_password

# JWT settings
SECRET_KEY = "6ac2e98b4b18fe2f5b79b87d61b32c139dccc5eb1a13c5db9cb7cf9a35cdbf74"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

router = APIRouter(prefix="/auth", tags=["auth"])


# ---------------------------
# REGISTER
# ---------------------------
@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserRegister):
    existing = users_collection.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = hash_password(user.password)

    user_doc = {
        "email": user.email,
        "password": hashed_pw,
        "fullname": user.fullname or ""
    }

    result = users_collection.insert_one(user_doc)

    return {"message": "User registered successfully", "id": str(result.inserted_id)}


# ---------------------------
# LOGIN
# ---------------------------
@router.post("/login")
def login(user: UserLogin):
    db_user = users_collection.find_one({"email": user.email})

    if not db_user:
        raise HTTPException(status_code=400, detail="User not found")

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=400, detail="Incorrect password")

    # Create token
    token = jwt.encode(
        {"user_id": str(db_user["_id"])},
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    return {"access_token": token, "token_type": "bearer"}


# ---------------------------
# GET CURRENT USER (/auth/me)
# ---------------------------
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return {"user_id": user_id}

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


@router.get("/me")
def me(user = Depends(get_current_user)):
    return user
