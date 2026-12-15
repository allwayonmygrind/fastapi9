#타입힌트
#FastAPI는 함수에 등록된 "타입 힌트"를 보고 입력값 검사/변환 수행, 문서 반영


print('typehint01.py')

# 1. 타입힌트 : 변수/매개변수/반환값(return) 자료형을 적어두기
# > 파이썬 입장
#   실행할때 타입힌트를 검사하지 않는다
# > FastAPI 안에 있는 pydantic 입장
#   작성한 타입을 기반으로 검증 수행

# name = '나이름'
name : str = '나이름'
age : int = 25
height : float = 175.6
is_student : bool = True

print(name, age, height, is_student)

age2 : int = '스물일곱살'   #오류가 발생하지 않고, 실행 됨
print(age2)

#사람이 보기엔 정확하게 타입을 명시하겠다 라는 관점도 있고 FastAPI에도 필요하다