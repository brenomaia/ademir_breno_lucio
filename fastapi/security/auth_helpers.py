from datetime import datetime, timedelta, timezone
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import jwt
from passlib.context import CryptContext
from typing import Annotated

# auth context
SECRET_KEY = "LOCAL_TEST_KEY_IN_PROD_USE_ENV_VAR"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRATION_IN_MINUTES = 30

SCOPES = {
    "admin:all": "Role de admin"
}

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token', scopes=SCOPES)

credentials = {
    "admin": {
        "username": "admin",
        "hashed_password": pwd_context.hash("admin"[:72]),
    }
}

# Helper Functions 

def generate_token(username: str, password: str) -> str:
    db_user = credentials.get(username)

    if not db_user:
        print("User not found")
        raise Exception("user not found")

    if not pwd_context.verify(password, db_user.get('hashed_password')):
        print("Password is incorrect.")
        raise Exception("Password invalid")

    data = {"sub": username, "scopes": list(SCOPES.keys())}
    expire = datetime.now(timezone.utc) + (timedelta(minutes=ACCESS_TOKEN_EXPIRATION_IN_MINUTES))
    data['exp'] = expire
    return jwt.encode(data, SECRET_KEY, ALGORITHM)

def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            return None
    except jwt.PyJWTError as e:
        print(e)
        return None

    user_dict = credentials.get(username)
    if user_dict is None:
        raise Exception("User not found")
    
    return user_dict