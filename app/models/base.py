# app/models/base.py
from sqlalchemy import Column, DateTime
from datetime import datetime, timezone
from sqlalchemy.orm import declarative_mixin

@declarative_mixin
class TimestampMixin:
    created_at = Column(DateTime, default=datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc), nullable=False)


@declarative_mixin
class SoftDeleteMixin:
    deleted_at = Column(DateTime, nullable=True)