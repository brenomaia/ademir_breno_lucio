from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated

from security.auth_helpers import get_current_user

predict_router = APIRouter()

@predict_router.post("/predict")
async def predict(current_user: Annotated[get_current_user, Depends()]):
    if not current_user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED)
    return {"message": "Intent"}
