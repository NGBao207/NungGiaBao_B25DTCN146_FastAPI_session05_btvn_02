from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {"student_id": "SV001", "course_id": 1}
]

class Enrollment(BaseModel):
    student_id: str
    course_id: int

@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: Enrollment):
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Student already enrolled in this course"
            )

    new_enrollment = enrollment.model_dump()
    enrollments.append(new_enrollment)

    return {
        "message": "Enrollment created successfully",
        "data": new_enrollment
    }