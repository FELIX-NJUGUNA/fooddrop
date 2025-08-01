from datetime import datetime, timedelta
from jose import JWTError, jwt
from app.core.enums import UserRole

SECRET_KEY = "A0uCH9gtLxz9Wm9gn46aDoNgIE_2V5ILsM7NFEuHNKY"  # move this to .env later
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 1 day

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
