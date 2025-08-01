from fastapi import FastAPI
from app.auth.otp_routes import router as otp_router
from app.database import engine
from app.models import user 

user.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FoodDrop API",
    version="1.0.0"
)

app.include_router(otp_router)

