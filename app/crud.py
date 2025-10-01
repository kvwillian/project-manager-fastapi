from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app import models_db, schemas
from uuid import UUID

#--- Projects CRUD operations ---   

async def create_project(session: AsyncSession, project: schemas.ProjectCreate) -> schemas.ProjectOut:
    new_project = models_db.Project(**project.dict())
    session.add(new_project)
    await session.commit()
    await session.refresh(new_project)
    return schemas.ProjectOut.from_orm(new_project)

async def get_project(session: AsyncSession, project_id: str) -> schemas.ProjectOut:
    result = await session.execute(select(models_db.Project).where(models_db.Project.id == project_id))
    return result.scalar_one_or_none() 

async def get_all_projects(session: AsyncSession, skip: int = 0, limit: int = 10):
    result = await session.execute(
        select(models_db.Project).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def update_project(session: AsyncSession, project_id: UUID, project: schemas.ProjectUpdate):
    db_project = await get_project(session, project_id)
    if not db_project:
        return None
    for key, value in project.dict(exclude_unset=True).items():
        setattr(db_project, key, value)
    await session.commit()
    await session.refresh(db_project)
    return db_project

async def delete_project(session: AsyncSession, project_id: UUID):
    db_project = await get_project(session, project_id)
    if db_project:
        await session.delete(db_project)
        await session.commit()   
    return db_project

#--- Tasks CRUD operations ---   

async def create_task(session: AsyncSession, project_id: UUID, task: schemas.TaskCreate):
    new_task = models_db.Task(**task.dict(), project_id=project_id)
    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)
    return new_task

async def get_tasks(session: AsyncSession, project_id: UUID, skip: int = 0, limit: int = 10):
    # Get total count for pagination
    count_result = await session.execute(
        select(models_db.Task).where(models_db.Task.project_id == project_id)
    )
    total = len(count_result.scalars().all())
    
    # Get paginated results
    result = await session.execute(
        select(models_db.Task)
        .where(models_db.Task.project_id == project_id)
        .order_by(models_db.Task.priority.desc())
        .offset(skip).limit(limit)
    )
    tasks = result.scalars().all()
    
    return tasks, total

async def update_task(session: AsyncSession, task_id: UUID, task: schemas.TaskUpdate):
    result = await session.execute(select(models_db.Task).where(models_db.Task.id == task_id))
    db_task = result.scalar_one_or_none()
    if not db_task:
        return None
    for key, value in task.dict(exclude_unset=True).items():
        setattr(db_task, key, value)
    await session.commit()
    await session.refresh(db_task)
    return db_task


async def delete_task(session: AsyncSession, task_id: UUID):
    result = await session.execute(select(models_db.Task).where(models_db.Task.id == task_id))
    db_task = result.scalar_one_or_none()
    if db_task:
        await session.delete(db_task)
        await session.commit()
    return db_task