from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.project import ProjectCreate, ProjectOut
from app.services.project_service import create_project, list_projects, get_project

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectOut, status_code=201)
def create_project_endpoint(payload: ProjectCreate, db: Session = Depends(get_db)):
    project = create_project(db, payload)
    return project


@router.get("", response_model=List[ProjectOut])
def list_projects_endpoint(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    return list_projects(db, skip=skip, limit=limit)


@router.get("/{project_id}", response_model=ProjectOut)
def get_project_endpoint(project_id: int, db: Session = Depends(get_db)):
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project
