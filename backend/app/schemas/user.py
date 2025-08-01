from pydantic import BaseModel
from app.core.enums import UserRole

class OTPRequest(BaseModel):
    phone: str
    role: UserRole

class OTPVerify(BaseModel):
    phone: str
    otp: str
    name: str
    role: UserRole
    restaurant_name: str | None = None  # only required for vendors

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole
