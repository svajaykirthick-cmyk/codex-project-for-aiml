from pydantic import BaseModel, Field
from app.core.enums import HouseType, Role


class OTPRequestIn(BaseModel):
    phone: str = Field(min_length=10, max_length=20)
    purpose: str = Field(default="login")
    captcha_token: str | None = None


class OTPVerifyIn(BaseModel):
    phone: str
    otp: str = Field(min_length=4, max_length=8)
    role: Role
    name: str | None = None


class TokenOut(BaseModel):
    access_token: str
    refresh_token: str
    role: Role


class RefreshIn(BaseModel):
    refresh_token: str


class UserOut(BaseModel):
    id: str
    name: str | None
    phone: str
    role: Role


class UserUpdateIn(BaseModel):
    name: str | None = None


class TenantProfileIn(BaseModel):
    occupation: str
    company: str
    transfer_location: str | None = None
    preferred_location: str
    expected_rent: float
    family_members: int
    preferred_house_type: HouseType


class PropertyIn(BaseModel):
    address: str
    pincode: str
    rent: float
    house_type: HouseType
    description: str
    bedrooms: int
    water_available: bool = True
    electricity_meter_available: bool = True
    parking_available: bool = False


class PropertyOut(BaseModel):
    id: str
    address: str
    pincode: str
    rent: float
    house_type: HouseType
    description: str
    bedrooms: int
    verified: bool


class PresignIn(BaseModel):
    file_name: str
    content_type: str
    media_type: str


class PresignOut(BaseModel):
    upload_url: str
    object_key: str


class DocumentUploadRequestIn(BaseModel):
    document_type: str
    file_name: str
    content_type: str
    file_size: int


class DocumentConfirmIn(BaseModel):
    document_type: str
    file_url: str


class ChatbotQueryIn(BaseModel):
    question: str


class ChatbotOut(BaseModel):
    answer: str
