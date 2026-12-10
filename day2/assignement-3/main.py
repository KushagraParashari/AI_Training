from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models.mission_model
import services.mission_service
from config.database import engine, get_db
from schemas.mission_schema import (
    MissionCreate,
    MissionUpdate,
    MissionResponse
)
models.mission_model.Base.metadata.create_all(bind=engine)
app=FastAPI(
    title="Astronaut Space Mission Management System"
)
@app.post("/missions", response_model=MissionResponse, status_code=201)
def create_mission(mission: MissionCreate, db: Session = Depends(get_db)):
    return services.mission_service.create_mission(db, mission)

@app.get("/missions", response_model=list[MissionResponse])
def get_missions(
    db: Session = Depends(get_db)
):
    return services.mission_service.get_all_missions(db)

@app.get("/missions/{mission_id}", response_model=MissionResponse)
def get_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = services.mission_service.get_mission_by_id(db, mission_id)
    if mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )
    return mission

@app.put("/missions/{mission_id}", response_model=MissionResponse)
def update_mission(mission_id: int, mission_data: MissionUpdate, db: Session = Depends(get_db)):
    mission = services.mission_service.update_mission(
        db,
        mission_id,
        mission_data
    )
    if mission is None:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )
    return mission

@app.delete("/missions/{mission_id}")
def delete_mission(mission_id: int, db: Session = Depends(get_db)):
    result = services.mission_service.delete_mission(db, mission_id)
    if not result:
        raise HTTPException(
            status_code=404,
            detail="Mission not found"
        )
    return {
        "message": "Mission deleted successfully"
    }
 
@app.get("/missions/active", response_model=list[MissionResponse])
def get_active_missions(db: Session = Depends(get_db)):
    return services.mission_service.get_active_missions(db)


