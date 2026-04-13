from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project
from app.schemas.project import ProjectCreate


def create_project(db: Session, data: ProjectCreate) -> Project:
    project = Project(
        user_id=data.user_id,
        title=data.title,
        description=data.description,
        deadline_at=data.deadline_at,
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def list_projects(db: Session, skip: int = 0, limit: int = 100) -> List[Project]:
    stmt = select(Project).offset(skip).limit(limit).order_by(Project.id.desc())
    return list(db.execute(stmt).scalars().all())


def get_project(db: Session, project_id: int) -> Optional[Project]:
    return db.get(Project, project_id)
