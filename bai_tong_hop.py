from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def search_courses(mode = None, category = None):
    result = []
    
    if mode and category:
        for course in courses:
            if course["mode"] == mode and course["category"] == category:
                result.append(course)
        return result
        
    elif mode:
        for course in courses:
            if course["mode"] == mode:
                result.append(course)
        return result
        
    elif category:
        for course in courses:
            if course["category"] == category:
                result.append(course)
        return result
        
    return courses

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
            
    return {
        "message": "Không tìm thấy khóa học"
    }