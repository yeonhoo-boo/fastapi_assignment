import json
import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
DB_FILE = "courses.json"

# 1. Postman에서 보낼 데이터 구조를 정의합니다 (Pydantic 모델)
# 이 규칙에 맞지 않는 엉뚱한 데이터(예: 필수 항목 누락 등)가 오면,
# FastAPI가 알아서 에러 응답을 보내고 서버는 안전하게 실행 상태를 유지합니다.
class Course(BaseModel):
    course_name: str
    year: int
    semester: int
    grade: str

# 공통 함수: JSON 파일 읽기
def read_courses():
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

# 공통 함수: JSON 파일 쓰기
def write_courses(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# [기능 1] GET /courses : 전체 수강기록 반환
@app.get("/courses")
def get_courses():
    courses = read_courses()
    return courses


# [기능 2] POST /courses : 새로운 수강기록 추가
@app.post("/courses")
def create_course(course: Course):
    # 1. 기존 파일에 있던 수강기록 리스트를 읽어옵니다.
    courses = read_courses()
    
    # 2. Postman으로 받은 데이터를 Python 딕셔너리 형태로 변환합니다.
    new_course = course.model_dump()
    
    # 3. 기존 리스트 맨 뒤에 새 과목을 추가합니다.
    courses.append(new_course)
    
    # 4. 추가된 전체 리스트를 다시 JSON 파일에 덮어씁니다.
    write_courses(courses)
    
    # 5. 성공 메시지와 함께 추가된 데이터를 반환합니다.
    return {"message": "수강기록이 성공적으로 추가되었습니다.", "data": new_course}