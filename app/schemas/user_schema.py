# app/schemas/user_schema.py
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    nama_depan: str
    nama_belakang: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    user_id: int
    nama_depan: str
    nama_belakang: str
    email: EmailStr
    photo: str
    token: str

    class Config:
        from_attributes = True  # penting untuk ORM