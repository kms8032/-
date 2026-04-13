from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# Alembic autogenerate가 모든 모델을 인식하도록 import (사이드이펙트 등록)
# noqa 주석은 린터가 미사용 임포트를 경고하지 않도록 하기 위함
from app.models.user import User  # noqa: F401
from app.models.project import Project  # noqa: F401
from app.models.task import Task  # noqa: F401
from app.models.meeting import Meeting  # noqa: F401

__all__ = ["Base", "User", "Project", "Task", "Meeting"]
