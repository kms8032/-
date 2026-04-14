from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskCreate, TaskOut, TaskUpdate
from app.services.task_service import (
    create_task,
    delete_task,
    list_tasks_by_project,
    update_task,
)

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskOut, status_code=201)
def create_task_endpoint(payload: TaskCreate, db: Session = Depends(get_db)):
    task = create_task(db, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Project not found")
    return task


@router.get("", response_model=List[TaskOut])
def list_tasks_endpoint(
    project_id: int = Query(..., ge=1),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    tasks = list_tasks_by_project(db, project_id=project_id, skip=skip, limit=limit)
    if tasks is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return tasks


@router.patch("/{task_id}", response_model=TaskOut)
def update_task_endpoint(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    task = update_task(db, task_id, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def delete_task_endpoint(task_id: int, db: Session = Depends(get_db)):
    deleted = delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
