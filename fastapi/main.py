from fastapi import FastAPI, status
from routes.auth import auth_router
from routes.predict import predict_router

app = FastAPI()

@app.get("/health", status_code=status.HTTP_200_OK)
async def home() -> dict:
    return {"message": "Api is healthy!"}

app.include_router(auth_router)
app.include_router(predict_router)