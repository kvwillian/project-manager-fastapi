from fastapi import FastAPI, Depends, HTTPException
from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
import math

from app.db import engine, Base, get_session
from app import schemas, crud
from app.auth import verify_api_key

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
#--- Projects Endpoints ---
        
@app.post("/projects/", response_model=schemas.ProjectOut)
async def create_project(
    project: schemas.ProjectCreate, 
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    return await crud.create_project(session, project)

@app.get("/projects/{project_id}", response_model=schemas.ProjectOut)
async def read_project(
    project_id: str, 
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    project = await crud.get_project(session, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.get("/projects/", response_model=List[schemas.ProjectOut])
async def list_projects(
    skip: int = 0, 
    limit: int = 10, 
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    return await crud.get_all_projects(session, skip, limit)

@app.put("/projects/{project_id}", response_model=schemas.ProjectOut)
async def update_project(
    project_id: UUID, 
    project: schemas.ProjectUpdate, 
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    updated = await crud.update_project(session, project_id, project)
    if not updated:
        raise HTTPException(status_code=404, detail="Project not found")
    return updated

@app.delete("/projects/{project_id}")
async def delete_project(
    project_id: UUID, 
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    deleted = await crud.delete_project(session, project_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": "Project deleted"}

#--- Tasks Endpoints ---

@app.post("/projects/{project_id}/tasks/", response_model=schemas.TaskOut)
async def create_task(
    project_id: UUID, 
    task: schemas.TaskCreate, 
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    return await crud.create_task(session, project_id, task)

@app.get("/projects/{project_id}/tasks/", response_model=schemas.PaginatedResponse[schemas.TaskOut])
async def list_tasks(
    project_id: UUID,
    page: int = 1,
    per_page: int = 10,
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    # Convert page to skip
    skip = (page - 1) * per_page
    
    # Get tasks and total count
    tasks, total = await crud.get_tasks(session, project_id, skip, per_page)
    
    # Calculate pagination metadata
    total_pages = math.ceil(total / per_page) if total > 0 else 1
    has_next = page < total_pages
    has_prev = page > 1
    
    pagination_meta = schemas.PaginationMeta(
        page=page,
        per_page=per_page,
        total=total,
        total_pages=total_pages,
        has_next=has_next,
        has_prev=has_prev
    )
    
    return schemas.PaginatedResponse[schemas.TaskOut](
        items=tasks,
        pagination=pagination_meta
    )

@app.put("/tasks/{task_id}", response_model=schemas.TaskOut)
async def update_task(
    task_id: UUID,
    task: schemas.TaskUpdate,
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    updated = await crud.update_task(session, task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated


@app.delete("/tasks/{task_id}")
async def delete_task(
    task_id: UUID,
    session: AsyncSession = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    deleted = await crud.delete_task(session, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}