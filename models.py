from pydantic import BaseModel, Field # базовая моддель
from typing import Optional #Необязательные параметры
from datetime import datetime #Работа с датами
from enum import Enum #Константы 
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base

class todoStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    CONMPLETED = "completed"

class TodoBase(BaseModel):
    title: str =Field(..., min_length=1, max_length=200, description="Название")
    description: Optional[str] = Field(None,max_length=1000, description="Описание" )
    status: TodoStatus = Field(default=todoStatus.PENDING, description="Статус")

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional [todoStatus] = None

class TodoInDB(TodoBase):
    id : int
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class TodoResponse(TodoInDB):
    "Модель для ответа"
    pass 