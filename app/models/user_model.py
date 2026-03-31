from sqlalchemy import Column, Integer, String
from app.db.database import Base
from app.models.base import TimestampMixin, SoftDeleteMixin

class UserModel(Base, TimestampMixin, SoftDeleteMixin):
    __tablename__ = "user_m"

    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    email = Column(String, unique=True)
    nama_depan = Column(String, nullable=False)
    nama_depan = Column(String, nullable=False)
    photo = Column(String, nullable=True)
    password = Column(String, nullable=False)
    token = Column(String, nullable=True)