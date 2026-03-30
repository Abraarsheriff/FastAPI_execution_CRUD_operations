from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, Employee, Department, Project, EmployeeProject
from model import (
    EmployeeDetails, EmployeeaddDetails,
    DepartmentDetails, DepartmentaddDetails,
    ProjectDetails, ProjectaddDetails,
    EmployeeProjectDetails, EmployeeProjectaddDetails
)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# === EMPLOYEE ENDPOINTS ===
@app.post("/post_employees", response_model=EmployeeaddDetails)
def create_employee(data: EmployeeDetails, db: Session = Depends(get_db)):
    new_emp = Employee(**data.model_dump())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

@app.get("/get_employees", response_model=list[EmployeeaddDetails])
def read_employees(db: Session = Depends(get_db)):
    return db.query(Employee).all()

@app.put("/update_employees/{id}", response_model=EmployeeaddDetails)
def update_employee(id: int, data: EmployeeDetails, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    for key, value in data.model_dump().items():
        setattr(emp, key, value)
    db.commit()
    return emp

@app.delete("/delete_employees/{id}")
def delete_employee(id: int, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    db.delete(emp)
    db.commit()
    return {"message": "Employee deleted"}

# === DEPARTMENT ENDPOINTS ===
@app.post("/post_departments", response_model=DepartmentaddDetails)
def create_department(data: DepartmentDetails, db: Session = Depends(get_db)):
    new_dept = Department(**data.model_dump())
    db.add(new_dept)
    db.commit()
    db.refresh(new_dept)
    return new_dept

@app.get("/get_departments", response_model=list[DepartmentaddDetails])
def read_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@app.put("/update_departments/{id}", response_model=DepartmentaddDetails)
def update_department(id: int, data: DepartmentDetails, db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    for key, value in data.model_dump().items():
        setattr(dept, key, value)
    db.commit()
    return dept

@app.delete("/delete_departments/{id}")
def delete_department(id: int, db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    db.delete(dept)
    db.commit()
    return {"message": "Department deleted"}

# === PROJECT ENDPOINTS ===
@app.post("/post_projects", response_model=ProjectaddDetails)
def create_project(data: ProjectDetails, db: Session = Depends(get_db)):
    new_proj = Project(**data.model_dump())
    db.add(new_proj)
    db.commit()
    db.refresh(new_proj)
    return new_proj

@app.get("/get_projects", response_model=list[ProjectaddDetails])
def read_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()

@app.put("/update_projects/{id}", response_model=ProjectaddDetails)
def update_project(id: int, data: ProjectDetails, db: Session = Depends(get_db)):
    proj = db.query(Project).filter(Project.id == id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    for key, value in data.model_dump().items():
        setattr(proj, key, value)
    db.comment()
    return proj

@app.delete("/delete_projects/{id}")
def delete_project(id: int, db: Session = Depends(get_db)):
    proj = db.query(Project).filter(Project.id == id).first()
    if not proj:
        raise HTTPException(status_code=404, detail="Project not found")
    db.delete(proj)
    db.commit()
    return {"message": "Project deleted"}

# === EMPLOYEE-PROJECT ENDPOINTS ===
@app.post("/post_employee-projects", response_model=EmployeeProjectaddDetails)
def create_employee_project(data: EmployeeProjectDetails, db: Session = Depends(get_db)):
    new_assign = EmployeeProject(**data.model_dump())
    db.add(new_assign)
    db.commit()
    db.refresh(new_assign)
    return new_assign

@app.get("/get_employee-projects", response_model=list[EmployeeProjectaddDetails])
def read_employee_projects(db: Session = Depends(get_db)):
    return db.query(EmployeeProject).all()

@app.put("/update_employee-projects/{id}", response_model=EmployeeProjectaddDetails)
def update_employee_project(id: int, data: EmployeeProjectDetails, db: Session = Depends(get_db)):
    assign = db.query(EmployeeProject).filter(EmployeeProject.id == id).first()
    if not assign:
        raise HTTPException(status_code=404, detail="Assignment not found")
    for key, value in data.model_dump().items():
        setattr(assign, key, value)
    db.commit()
    return assign

@app.delete("/delete_employee-projects/{id}")
def delete_employee_project(id: int, db: Session = Depends(get_db)):
    assign = db.query(EmployeeProject).filter(EmployeeProject.id == id).first()
    if not assign:
        raise HTTPException(status_code=404, detail="Assignment not found")
    db.delete(assign)
    db.commit()
    return {"message": "Assignment deleted"}