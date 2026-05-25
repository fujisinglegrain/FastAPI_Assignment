from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()
FILE_PATH = "courses.json"

# POST 요청 시 받을 데이터의 형식 정의
class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

@app.get("/courses")
def get_courses():
    # 파일이 없으면 빈 리스트 반환
    if not os.path.exists(FILE_PATH):
        return []
        
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

@app.post("/courses")
def add_course(course: Course):
    # 1. 기존 데이터 읽어오기
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []
        
    # 2. 새로운 데이터 추가 (Pydantic 모델을 딕셔너리로 변환)
    data.append(course.model_dump())
    
    # 3. 변경된 데이터를 다시 파일에 쓰기
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        
    return {"message": "과목이 성공적으로 추가되었습니다.", "course": course}