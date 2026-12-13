from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
 
import models.company_model
import services.company_service
 
from config.database import engine, get_db
 
from schemas.company_schema import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse
)
 
 
# Create database tables
models.company_model.Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="Construction Project Management System")
 
 
# 1. CREATE PROJECT
@app.post("/projects", response_model=ProjectResponse, status_code=201)
def create_project(
    project: ProjectCreate,
    db: Session = Depends(get_db)
):
 
    return services.company_service.create_project(db, project)
 
 
# 2. GET ALL PROJECTS
@app.get("/projects", response_model=list[ProjectResponse])
def get_projects(db: Session = Depends(get_db)):
 
    return services.company_service.get_all_projects(db)
 
 
# 3. GET PROJECT BY ID
@app.get("/projects/{project_id}", response_model=ProjectResponse)
def get_project(
    project_id: int,
    db: Session = Depends(get_db)
):
 
    project = services.company_service.get_project_by_id(db, project_id)
 
    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
 
    return project
 
 
# 4. UPDATE PROJECT
@app.put("/projects/{project_id}", response_model=ProjectResponse)
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    db: Session = Depends(get_db)
):
 
    project = services.company_service.update_project(
        db, project_id, project_data
    )
 
    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
 
    return project
 
 
# 5. DELETE PROJECT
@app.delete("/projects/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db)
):
 
    result = services.company_service.delete_project(db, project_id)
 
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
 
    return {"message": "Project deleted successfully"}
 
 
# 6. ADDITIONAL TASK: PROJECTS BELOW 50%
@app.get("/projects/incomplete", response_model=list[ProjectResponse])
def get_incomplete_projects(
    db: Session = Depends(get_db)
):
 
    return services.company_service.get_incomplete_projects(db)


