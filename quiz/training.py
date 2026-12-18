from fastapi import FastAPI,Path,Query
from typing import Annotated
from pydantic import BaseModel,Field
from enum import Enum 

app = FastAPI()

@app.get('/items/{item_id}')
def get_items(
    item_id:int=Path(ge=1, le=100)
):
    return {'id': item_id}

# ----------------------

@app.get('/shop')
def get_shop(
    price:Annotated[int, Query(ge=0, lt=10000)] = 500
):
    return {'price': price}

#-----------------------

class Character(BaseModel):
    name:str = Field(min_length=2, max_length=10)
    level:int = Field(default=1, ge=1, le=100)

@app.post('/character')
def create_character(character:Character):
    return {'name': character.name, 'level': character.level}

#----------------------

@app.get('/character/{character_id}')
def get_character(
    character_id:int = Path(ge=1),
    level:int|None = Query(default=None, ge=1, le=100)
):
    return {'id':character_id, 'level': level}

# ------------------------

class Job(str, Enum):
    warrior = 'warrior'
    wizard = 'wizard'
    archer = 'archer'


@app.get('/job/{job}')
def get_job(
    job:Job
):
    return {'job':job}

#-----------------------

@app.get('/items')
def get_item(
    item_type:list[str] = Query(default=[], alias='item-type')
):
    return {'types': item_type}

#-----------------------

items = [
    {"name": "장검", "price": 500},
    {"name": "방패", "price": 1200},
    {"name": "물약", "price": 300},
    {"name": "활", "price": 1000}
]

result = []
for item in items:
    if item['price'] < 1000:
        result.append(item['name'])

#----------------------

characters = [
    {"name": "스텔라", "level": 30, "job": "wizard"},
    {"name": "루나", "level": 50, "job": "wizard"},
    {"name": "레온", "level": 40, "job": "warrior"},
    {"name": "아리아", "level": 10, "job": "wizard"}
]

result = []
for chara in characters:
    if chara['level'] >= 30 and chara['job'] == 'wizard':
        result.append(chara)

#--------------------

result = []
min_level = 30
job = None
for cha in characters:
    if min_level is not None and cha['level'] < min_level:
        continue
    if job is not None and cha['job'] != job:
        continue
    
    result.append(cha['name'])
print(result)

#-------------------

inventory = ["검", "방패", "활", "물약", "갑옷", "반지", "목걸이"]

skip = 2
limit = 3

print({'total': len(inventory), 'items': inventory[skip:skip+limit]})

#------------------

items = [
    {"name": "화염검", "tags": ["무기", "화염"]},
    {"name": "얼음검", "tags": ["무기", "냉기"]},
    {"name": "화염갑옷", "tags": ["방어구", "화염"]},
    {"name": "화염지팡이", "tags": ["무기", "화염"]}
]

search_tags = ["무기", "화염"]

result = []

for item in items:
    if item['tags'] == search_tags:
        result.append(item['name'])

#&

