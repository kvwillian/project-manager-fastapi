from pydantic import BaseModel
from typing import Optional, List, Generic, TypeVar
from datetime import datetime
from uuid import UUID

# Generic type for pagination
T = TypeVar('T')


# ---- Project Schema -----

class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    
class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(ProjectBase):
    pass

class ProjectOut(ProjectBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
    
# ---- Task Schema -----

class TaskBase(BaseModel):
    title: str
    priority: int
    completed: Optional[bool] = False
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    pass

class TaskOut(TaskBase):
    id: UUID
    project_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True

# ---- Pagination Schema -----

class PaginationMeta(BaseModel):
    page: int
    per_page: int
    total: int
    total_pages: int
    has_next: bool
    has_prev: bool

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    pagination: PaginationMeta
