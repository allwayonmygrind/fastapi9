from enum import Enum
from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()

class Subject(str, Enum):
    kor = "kor"
    eng = "eng"
    math = "math"

scores = {
1: {"kor": 90, "eng": 85, "math": 95},
2: {"kor": 70, "eng": 100, "math": 80},
}

@app.get("/students/{student_id}/scores/{subject}")
def get_score(
    subject: Subject,
    student_id: int = Path(ge=1 , le=100)
):
    if student_id not in scores:
        return {"message": "학생이 없습니다"}
    else:
        return {
            "student_id" : student_id,
            "subject" : subject,
            "score" : scores[student_id][subject]}

#--------------

products = ["사과", "바나나", "포도", "귤", "배", "딸기", "수박"]

@app.get("/products")
def get_products(
    skip:int = Query(default=0, ge=0),
    limit:int = Query(default=3, ge=1, le=10)
):
    return {
    "total": len(products),
    "items": products[skip:skip + limit] 
}

#------------------


books = [
{"title": "파이썬 코딩 도장", "price": 32000},
{"title": "혼자 공부하는 파이썬", "price": 22000},
{"title": "FastAPI 웹 개발", "price": 30000},
{"title": "자바의 정석", "price": 36000},
]

@app.get('/books')
def get_books(
    keyword:str|None=Query(default=None),
    min_price:int|None=Query(default=None, ge=0),
    max_price:int|None=Query(default=None, ge=0)
):
    if min_price is not None and max_price is not None and min_price > max_price:
        return {"message": "가격 범위가 잘못되었습니다"}
    
    result = []
    for book in books:
        if keyword is not None and keyword not in book['title']:
            continue
        if min_price is not None and book['price'] < min_price:
            continue
        if max_price is not None and book['price'] > max_price:
            continue
        result.append(book)
    return {"count" : len(result), "books":result}

#-------------------

menus = [
{"name": "김치찌개", "tags": ["매운", "국물"]},
{"name": "떡볶이", "tags": ["매운", "분식"]},
{"name": "된장찌개", "tags": ["국물"]},
{"name": "냉면", "tags": ["차가운", "면"]},
]

@app.get('/menus')
def get_menus(
    menu_tag:list[str] = Query(default=[], alias="menu-tag")
):
    result = []
    for menu in menus:
        if all(tag in menu["tags"] for tag in menu_tag):
            result.append(menu["name"])

    return result