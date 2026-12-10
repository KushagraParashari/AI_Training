from sqlalchemy.orm import Session
from models.company_model import ConstructionProject
from schemas.company_schema import ProjectCreate, ProjectUpdate

def create_project(db: Session, project: ProjectCreate):
    new_project = ConstructionProject(
        project_name =project.project_name,
        location =project.location,
        project_manager =project.project_manager,
        budget =project.budget,
        completion_percentage =project.completion_percentage
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project
def get_all_projects(db: Session):
    return db.query(ConstructionProject).all()

def get_project_by_id(db: Session, project_id: int):
    return db.query(ConstructionProject).filter(
        ConstructionProject.project_id == project_id
    ).first()

def update_project(
    db: Session,
    project_id: int,
    project_data: ProjectUpdate
):
    project = get_project_by_id(db, project_id)
    if project is None:
        return None
    project.project_name = str(project_data.project_name) #type:ignore
    project.location = str(project_data.location)  #type:ignore
    project.project_manager = project_data.project_manager#type:ignore
    project.budget = project_data.budget#type:ignore
    project.completion_percentage = project_data.completion_percentage #type:ignore
    db.commit()
    db.refresh(project)
    return project

def delete_project(db: Session, project_id: int):
    project = get_project_by_id(db, project_id)
    if project is None:
        return False
    db.delete(project)
    db.commit()
    return True


def get_incomplete_projects(db: Session):

    return db.query(ConstructionProject).filter(
        ConstructionProject.completion_percentage<50
    ).all()