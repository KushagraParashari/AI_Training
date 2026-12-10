from pydantic import BaseModel, Field, ConfigDict
 
 
# CREATE PROJECT
class ProjectCreate(BaseModel):
    project_name: str
    location: str
    project_manager:str
    budget: float = Field(gt=0)
    completion_percentage: int = Field(default=0,ge=0,le=100)

class ProjectUpdate(BaseModel):
    project_name: str
    location:str
    project_manager: str
    budget: float=Field(gt=0)
    completion_percentage: int = Field(ge=0,le=100)
class ProjectResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    project_id: int
    project_name:str
    location:str
    project_manager:str
    budget: float
    completion_percentage: int
    



