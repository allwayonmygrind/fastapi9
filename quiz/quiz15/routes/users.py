

from fastapi import APIRouter, HTTPException, status
from models.events import Event
from models.users import User, UserSignIn, UserOut

user_router = APIRouter()

# user_router = APIRouter(prefix="/user", tags=["User"])

users = {}      # {email:User}

@user_router.post("/signup")
def signup_new_user(data:User) -> dict:

    #동일 사용자가 존재하면 중복 X
    if data.email in users:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일입니다.")

    users[data.email] = data # email(key) = User(data)

    return {"message":"가입 성공"}

@user_router.post("/signin")
def signin_user(user:UserSignIn) -> dict:
    if user.email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                    detail="존재하지 않는 사용자입니다.")

    #비밀번호 일치 여부
    # db역할 users -> User -> password  ==  요청정보 user -> password
    if users[user.email].password != user.password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                                        detail="잘못된 로그인 정보입니다.")
    return {"message": "로그인 성공"}

@user_router.get("/")
def getAllUser() -> list[UserOut]:
    return list(users.values())

@user_router.get("/{email}/events")
def getUserEvents(email:str) -> list[Event]:
    if email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return users[email].events or []
    