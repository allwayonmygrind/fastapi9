from fastapi import FastAPI
from datetime import date

app = FastAPI()

@app.get('/')
def welcome() :
    return {'message' : '퀴즈1 API 입니다'}

@app.get('/me')
def mylog() :
    return {'name':'김수빈', 'age':21, 'hobby':['스케이트보드','게임']}

@app.get('/menu')
def menu() -> list :
    return [{"name": "아메리카노", "price": 4500}, {"name": "라떼", "price": 5000}, {"name": "녹차", "price": 4800}]

@app.get('/menu/cheap')
def menu() -> list :
    menu = [
        {"name": "아메리카노", "price": 4500}, {"name": "라떼", "price": 5000}, {"name": "녹차", "price": 4800}
        ]

    result = []
    
    # for menus in menu: 
    #     if menus['price'] < 5000:
    #         result.append(menus['name'])

    result = [menu['name'] for menu in menu if menu['price'] < 5000]

    return result

@app.get('/today')
def today():
    # {"date": "2026-11-16", "weekday": "월"}

    weekdays = ['월', '화', '수', '목', '금', '토', '일']
    #            0     1     2    3     4     5    6

    d = date.today()
    result = {"date": d, "weekday": weekdays[d.weekday()]}

    # d.weekday() 화 : 1
    # weekday 표기 -> 0 1 2 3 4 5 6
                #   월 화 수 .....일

    # d. strftime("%a")
    # d. strftime("%A")

    return result