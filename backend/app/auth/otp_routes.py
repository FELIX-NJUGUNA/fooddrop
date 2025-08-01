from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.schemas.user import OTPRequest, OTPVerify, TokenResponse
from app.models.user import OTPCode, User
from app.auth.otp_service import generate_otp, get_expiry_time
from app.auth.jwt_handler import create_access_token
from app.core.enums import UserRole
from app.core.security import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/request-otp")
def request_otp(payload: OTPRequest, db: Session = Depends(get_db)):
    otp = generate_otp()
    expiry = get_expiry_time()

    # Delete any existing OTP for this phone
    db.query(OTPCode).filter(OTPCode.phone == payload.phone).delete()

    otp_code = OTPCode(phone=payload.phone, code=otp, expires_at=expiry)
    db.add(otp_code)
    db.commit()

    # Simulate SMS send
    print(f"🔐 OTP for {payload.phone}: {otp}")

    return {"message": "OTP sent successfully"}

@router.post("/verify-otp", response_model=TokenResponse)
def verify_otp(payload: OTPVerify, db: Session = Depends(get_db)):
    record = db.query(OTPCode).filter(OTPCode.phone == payload.phone).first()
    if not record or record.code != payload.otp:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    if record.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="OTP expired")

    # Check if user exists
    user = db.query(User).filter(User.phone == payload.phone).first()
    if not user:
        # New user
        role = db.query(OTPCode).filter(OTPCode.phone == payload.phone).first().code
        user = User(
            phone=payload.phone,
            name=payload.name,
            role=payload.role,
            restaurant_name=payload.restaurant_name if payload.role == UserRole.vendor else None
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    # Clean up OTP
    db.query(OTPCode).filter(OTPCode.phone == payload.phone).delete()
    db.commit()

    token = create_access_token({"sub": str(user.id), "role": user.role})
    return TokenResponse(access_token=token, role=user.role)

@router.get("/me")
def get_my_profile(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "role": current_user.role,
        "phone": current_user.phone,
        "restaurant_name": current_user.restaurant_name
    }
