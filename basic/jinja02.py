from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from pathlib import Path
from datetime import datetime

app = FastAPI()

#templates 폴더위치 : 현재 실행하는 이 파일의 경로 아래 templates 폴더
templates = Jinja2Templates(directory=Path(__file__).parent/"templates")

students = [
    {"name":"이름1", "score":91},
    {"name":"이름2", "score":92},
    {"name":"이름3", "score":93},
    {"name":"이름4", "score":94}
]

@app.get("/")
def index(request: Request, login:bool = False):
    return templates.TemplateResponse(request, "jinja02.html",
                                    {
                                        "username":"사용자",
                                        "students":students,
                                        "empty_list":[],
                                        "scores":{"국어":50, "영어":60, "수학":70},
                                        "login":login
                                    })
