from pydantic import BaseModel, Field, EmailStr
from datetime import date
from typing import Optional

class EmployeeDetails(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    email: str
    department_id: int
    salary: float = Field(gt=0)
    date_of_joining: date

class EmployeeaddDetails(EmployeeDetails):
    id: int
    class Config:
        from_attributes = True

# Department Models
class DepartmentDetails(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    manager: str = Field(min_length=2, max_length=50)
    location: str = Field(min_length=2, max_length=100)

class DepartmentaddDetails(DepartmentDetails):
    id: int
    class Config:
        from_attributes = True

# Project Models
class ProjectDetails(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str = Field(min_length=10, max_length=500)
    start_date: date
    end_date: Optional[date] = None
    budget: float = Field(gt=0)

class ProjectaddDetails(ProjectDetails):
    id: int
    class Config:
        from_attributes = True

# EmployeeProject Models
class EmployeeProjectDetails(BaseModel):
    employee_id: int
    project_id: int
    role: str = Field(min_length=2, max_length=50)
    hours_per_week: int = Field(gt=0, le=168)

class EmployeeProjectaddDetails(EmployeeProjectDetails):
    id: int
    class Config:
        from_attributes = True