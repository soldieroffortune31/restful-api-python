from sqlalchemy.orm import Session
from app.models.user_model import UserModel
from datetime import datetime, timezone
from app.schemas.user_schema import UserCreate

class UserRepository: 

    def get_all(self, db: Session):
        return db.query(UserModel).all()
    
    def get_by_id(self, db: Session, user_id: int):
        return db.query(UserModel).filter(UserModel.user_id == user_id)
    
    def create(self, db: Session, user_in: UserCreate):
        user = UserModel(**user_in.model_dump())
        db.add(user)
        return user
    
    def soft_delete(self, db: Session, user_id: int):
        user = db.query(UserModel).filter(
            UserModel.id == user_id,
            UserModel.deleted_at.is_(None)
        ).first()

        if not user:
            raise Exception("User not found")

        user.deleted_at = datetime.now(timezone.utc)
        return user