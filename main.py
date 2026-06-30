from fastapi import FastAPI,Query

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

@app.get("/courses", tags=["Courses"])
async def get_courses():
    return {"message": "Lấy danh sách khóa học thành công","data": courses}

@app.get("/courses/search", tags=["Courses"])

async def get_courses_search(mode : str = Query(default = None) , category : str = Query(default = None)):
    result = []

    for course in courses:
        if mode and course["mode"] != mode:
            continue
        if category and course["category"] != category:
            continue

        result.append(course)

    return {"message": "Lọc khóa học thành công","data": result}

@app.get("/courses/{course_id}")
async def get_courses_filter(course_id : int):
    for course in courses :
        if course["id"] == course_id:
            return {"message": f"Tìm thấy khóa học","data" : course}
        
    return {"message": "Không tìm thấy khóa học"}