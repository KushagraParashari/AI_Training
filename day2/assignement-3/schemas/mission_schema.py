from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class MissionCreate(BaseModel):
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int = Field(gt=0)
    mission_status: Literal["Planned","Active","Completed"] = "Planned"

class MissionUpdate(BaseModel):
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int=Field(gt=0)
    mission_status: Literal["Planned","Active","Completed"]

class MissionResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    mission_id: int
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int
    mission_status: str



