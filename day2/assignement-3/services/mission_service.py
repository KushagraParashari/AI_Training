from sqlalchemy.orm import Session
from models.mission_model import AstronautMission
from schemas.mission_schema import MissionCreate, MissionUpdate
 
def create_mission(db: Session, mission: MissionCreate):
    new_mission = AstronautMission(
        astronaut_name=mission.astronaut_name,
        mission_name=mission.mission_name,
        destination=mission.destination,
        mission_duration=mission.mission_duration,
        mission_status=mission.mission_status
    )
    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)
    return new_mission

def get_all_missions(db: Session): 
    return db.query(AstronautMission).all()

def get_mission_by_id(db: Session, mission_id: int): 
    return db.query(AstronautMission).filter(
        AstronautMission.mission_id == mission_id
    ).first()

def update_mission(
    db: Session,
    mission_id: int,
    mission_data: MissionUpdate
):
    mission = get_mission_by_id(db, mission_id)
    if mission is None:
        return None
    mission.astronaut_name = mission_data.astronaut_name # type: ignore
    mission.mission_name = mission_data.mission_name # type: ignore
    mission.destination = mission_data.destination # type: ignore
    mission.mission_duration = mission_data.mission_duration # type: ignore
    mission.mission_status = mission_data.mission_status # type: ignore
    db.commit() 
    db.refresh(mission)
    return mission

def delete_mission(db: Session, mission_id: int):
    mission = get_mission_by_id(db, mission_id)
    if mission is None:
        return False
    db.delete(mission)
    db.commit()
    return True

def get_active_missions(db: Session): 
    return db.query(AstronautMission).filter(
        AstronautMission.mission_status == "Active"
    ).all()



