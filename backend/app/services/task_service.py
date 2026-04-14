from __future__ import annotations

from datetime import datetime, timezone
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, data: TaskCreate) -> Optional[Task]:
    project = db.get(Project, data.project_id)
    if not project:
        return None

    task = Task(
        project_id=data.project_id,
        title=data.title,
        description=data.description,
        status=data.status,
        priority=data.priority,
        deadline_at=data.deadline_at,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def list_tasks_by_project(
    db: Session, project_id: int, skip: int = 0, limit: int = 100
) -> Optional[List[Task]]:
    project = db.get(Project, project_id)
    if not project:
        return None

    stmt = (
        select(Task)
        .where(Task.project_id == project_id)
        .offset(skip)
        .limit(limit)
        .order_by(Task.id.desc())
    )
    return list(db.execute(stmt).scalars().all())


def get_task(db: Session, task_id: int) -> Optional[Task]:
    return db.get(Task, task_id)


def update_task(db: Session, task_id: int, data: TaskUpdate) -> Optional[Task]:
    task = get_task(db, task_id)
    if not task:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    task.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = get_task(db, task_id)
    if not task:
        return False

    db.delete(task)
    db.commit()
    return True
