
'''
GET /event/         전체조회
GET /event/{id}     단건조회
POST /event/new     생성
DELETE /event/{id}  단건삭제
DELETE /event.      전체삭제
'''

from fastapi import APIRouter, HTTPException, status, Query
from models.events import Event,EventUpdate
from routes.users import users
from typing import Optional,Annotated

event_router = APIRouter()

events: list[Event] = []

@event_router.get("/search")
def searchEvents(tag:str)->list[Event]:
    result = []
    for event in events:
        if tag in event.tags:
            result.append(event)
    return result

# response_model 지정
# -> 응답 타입 list[Event] 모델로 응답시 FastAPI가 json 포맷 변환해서 반환
@event_router.get("/")
def getAllEvents(
    location:Optional[str]=None, 
    limit:Annotated[int, Query(ge=1, le=100)] = 10
    )-> list[Event]:
    if location is None:
        return events[:limit]
    result = []
    for event in events:
        if location == event.location:
            result.append(event)
    return result[:limit]

# prefix="/event"
@event_router.get("/{id}")
def getEvent(id:int) -> Event:
    for event in events:
        if event.id == id:
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다")

@event_router.post("/new", status_code=status.HTTP_201_CREATED)
def createEvent(event : Event, email:str) -> dict:
    if email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    for existing_event in events:
        if existing_event.id == event.id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="이미 존재하는 이벤트입니다"
            )

    
    events.append(event)
    if users[email].events is None:
        users[email].events = []
    users[email].events.append(event)
    return {"message":"이벤트 등록 성공"}

@event_router.delete("/{id}")
def deleteEvent(id:int) -> dict:
    for event in events:
        if event.id == id:
            events.remove(event)
            return {"message":"이벤트 삭제 성공"}
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="이벤트가 존재하지 않습니다")

@event_router.delete("/")
def delete_all_events() -> dict:
    events.clear()
    return {"message":"이벤트 전체 삭제 성공"}

@event_router.put("/{id}")
def putEvents(id:int, body:EventUpdate) -> Event:
    for event in events:
        if event.id == id:
            update_data = body.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(event, key, value)
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다")