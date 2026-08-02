from pydantic import BaseModel


class RegisterRequest(BaseModel):
    name: str
    phone: str
    pin: str  # 4-6 digit PIN, hashed before storage — never store or log plain
    device_id: str | None = None


class LoginRequest(BaseModel):
    phone: str
    pin: str
    device_id: str | None = None


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
