

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from book import book_router, OutOfStockError



app = FastAPI()

#app.include_router(book_router)


#문제5)
# api.py 에서 book_router 를 prefix="/api", tags=["도서"] 로 등록하고 /docs 에서 경로가 어떻게 바뀌는지 확인하세요.
app.include_router(book_router, prefix="/api", tags=["도서"])


#문제3.
# - 재고가 부족하면 사용자 정의 예외 `OutOfStockError` → 예외 처리기에서 409 와
# `{"error": "OUT_OF_STOCK", "title": 책제목, "stock": 남은재고}` 응답
@app.exception_handler(OutOfStockError)
def out_of_stock_handler(request:Request, ex:OutOfStockError):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT,
                        content={"error": "OUT_OF_STOCK", "title":ex.book.title, "stock": ex.book.stock})
