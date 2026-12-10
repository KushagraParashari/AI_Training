from pydantic import BaseModel, Field, ConfigDict
from typing import Literal
 
 
# CREATE MISSION
class MissionCreate(BaseModel):
 
    astronaut_name: str
 
    mission_name: str
 
    destination: str
 
    mission_duration: int = Field(gt=0)
 
    mission_status: Literal[
        "Planned",
        "Active",
        "Completed"
    ] = "Planned"
 
 
# UPDATE MISSION
class MissionUpdate(BaseModel):
 
    astronaut_name: str
 
    mission_name: str
 
    destination: str
 
    mission_duration: int = Field(gt=0)
 
    mission_status: Literal[
        "Planned",
        "Active",
        "Completed"
    ]
 
 
# RESPONSE
class MissionResponse(BaseModel):
 
    model_config = ConfigDict(from_attributes=True)
 
    mission_id: int
 
    astronaut_name: str
 
    mission_name: str
 
    destination: str
 
    mission_duration: int
 
    mission_status: str