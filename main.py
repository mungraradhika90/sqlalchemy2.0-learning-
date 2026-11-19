# from fastapi import FastAPI

# from database import engine, Base
# import models

# app = FastAPI()

# Base.metadata.create_all(bind=engine)


# # - base.metada contains information about your ORM models' tables.
# # - create_all() creates tables that don't already exist.
# # - bind=engine tells SQLAlchemy which database to use.

# # ==== important notes ====

# # - create_all() does not automatically modify existing tables when you add or change model columns.
# # - fro schema changes, use database migrations, commonly with alembic.
# # - for example : if your existing students table doesn't have a course colimn, changing models.py alone will n ot add that column.

# student = student(
#     name = "rahul",
#     age=21,
#     course="python"
# )

# db.add(student)
# db.commit()
# db.refresh(student)

# from sqlalchemy import select

# stmt = select(Student)
# students = db.scalars(stmt).all()

# # select(Student) builds a select statements.
# # db.scalars(stmt) executes it and returns scalar results.
# # .all() retrives all matching student objects.

# stmt = select(Student).where(Students.id == 1)
# student = db.scalars(stmt).first()

# student = db.get(Student, 1)
# if student is not None:
#     studnet.name = "Amit"
#     student.age = 22
    
#     db.commit()
#     db.refresh(student)
    
# student = db.get(student, 1)

# if student is not None:
#     db.delete(student)
#     db.commit()
    
# # Complete pagination with total count

# from sqlalchemy import select, func

# page = 1
# limit = 10
# offset = (page - 1) * limit

# # Get total students
# count_stmt = select(func.count()).select_from(Student)
# total = db.scalar(count_stmt)

# # Get students for current page
# stmt = (
#     select(Student)
#     .order_by(Student.id.asc())
#     .limit(limit)
# )

# student = db.scalars(stmt).all()
# return {
#     "total" : total,
#     "page" : page,
#     "limit" : limit,
#     "students" : students
# }

# # the session object, in conjuction with our orm mapped classes user and
# # address automatically track chnages to the objects as they are madde, which
# # result in sql statements that will be emitted the next time the session
# # flushes.below, we change one email address associated with "sandy", and also
# # add a new email address to "patrick",after emitting a select to retrieve the
# # row for "patrick" :


# try :
#     student = Student(
#         name = "rahul",
#         age = 21,
#         course = "python"
#     )
    
#     db.add(studnet)
#     db.commit()
#     db.refresh(student)
    
#     return {
#         "message": "Student added successfully",
#         "student_id": student.id
#     }
# except integrityerror:
#     db.rollback()
    
#     return {
#         "error" : "Database constraint violation"
#     }

# # Why is rollback() necessary?
# # - This is the most important part.
# # - When a database transaction fails during a flush or commit,
# #   the session enters a failed transaction state.
# # - You cannot safely continue using that transaction.

# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from sqlalchemy.exc import IntegrityError

# router = APIRouter()

# @router.post("/students/")
# def create_student(
#     student_data: StudentCreate,
#     db: Session = Depends(get_db)
# ):
#     try:
#         student = Student(
#             name=student_data.name,
#             age=student_data.age,
#             course=student_data.course
#         )
        
#         db.add(student)
#         db.commit()
#         db.refresh(student)
        
#         return {
#             "message": "studnet cretaed successfully",
#             "student_id": student.id
#         }
        
#     except IntegrityError:
#         db.rollback()
        
#         raise HTTPException(
#             status_code=400,
#             detail="Database constraint violation"
#         )
        
# from sqlalchemy import ForeignKey, String
# from sqlalchemy.orm import(
#     DeclarativeBase,
#     Mapped,
#     mapped_column,
#     relationship
# )

# class Base(DeclarativeBase):
#     pass

# class Student(Base):
#     __tablename__ = "students"
    
#     id: Mapped[int] = mapped_column(primary_key=True)
    
#     name: Mapped[str] = mapped_column(
#         String(100),
#         nullable=False
#     )
    
# class Course(Base):
#     __tablename__ = "courses"
    
#     id: Mapped[int] = mapped_column(
#         primary_key=True
#     )
    
#     course_name: Mapped[str] = mapped_column(
#         String(100),
#         nullable= False
#     )
    
#     student_id:Mapped[int] = mapped_column(
#         ForeignKey("students.id")
#     )
    
# class Student(Base):
#     __tablename__ = "students"
    
#     id: Mapped[int] = mapped_column(
#         primary_key=True
#     )
    
#     name: Mapped[str] = mapped_column(
#         String(100)
#     )
    
#     courses: Mapped[list["course"]] = relationship(
#         back_populates="student"
#     )
    
# for course in student.courses:
#     print(course.course_name)
    
# class Student(Base):
#     __tablename__ = "students"
    
#     id: Mapped[int] = mapped_column(
#         primary_key=True
#     )
    
#     name: Mapped[str] = mapped_column(
#         String(100)
#     )
    
#     courses : Mapped[list["course"]] = relationship(
#         back_populates="student"
#     )

@app.post(
    "/students/",
    response_model=StudentResponse
)
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db)
):
    
    student = Student(
        name=student_data.name,
        age=student_data.age,
        course=student_data.course
    )
    
    db.add(student)
    db.commit()
    db.refresh(student)
    
    return student

def get_user():
    return {
        "username": "Rahul",
        "role": "admin"
    }
    
@app.get("/profile/")
def profile(user: dict = Depends(get_user)):
    
    return user

@get.get("/students/{student_id}")
def get_student(student_id: int):
    pass

@app.post("/students/")
def create_student():
    pass

from fastapi import Depends, HTTPException

def verify_admin():
    user_role = "admin"
    
    if user_role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )
        
    return user_role

@app.get("/admin/dashboard/")
def admin_dashboard(
    role: str = Depends(verify_admin)
):
    return {
        "message": "Welcome Admin",
        "role": role
    }