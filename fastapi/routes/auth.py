from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from security.auth_helpers import pwd_context, generate_token

auth_router = APIRouter()


@auth_router.post("/auth/token")
async def authenticate(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    token = None
    try:
        token = generate_token(form_data.username, form_data.password)
    except Exception as e:
        print(e)
        raise HTTPException(status.HTTP_401_UNAUTHORIZED)
    return token