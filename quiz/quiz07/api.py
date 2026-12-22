

from fastapi import FastAPI

from book import book_router

app = FastAPI()

#app.include_router(book_router)


#문제5)
# api.py 에서 book_router 를 prefix="/api", tags=["도서"] 로 등록하고 /docs 에서 경로가 어떻게 바뀌는지 확인하세요.
app.include_router(book_router, prefix="/api", tags=["도서"])
