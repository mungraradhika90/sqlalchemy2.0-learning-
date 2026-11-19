# from sqlalchemy import String
# from sqlalchemy.orm import Mapped, mapped_column

# from database import Base

# class Student(Base):
    
#     __tablename__ = "students"
    
#     id : Mapped[int] = mapped_column(
#         primary_key=True,
#         index=True
#     )
    
#     name : Mapped[str] = mapped_column(
#         String(100),
#         nullable=False
#     )
    
#     age: Mapped[int] = mapped_column(
#         nullable=False
#     )
    
#     course: Mapped[str] = mapped_column(
#         String(100),
#         nullable=False
#     )

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Student(Base):
    __tablename__ = "students"
    
    id: Mapped[int] = mapped_column(
        primary_key=True
    )
    
    name: Mapped[str] = mapped_column(
        string(100),
        nullable=False
    )
    
    age: Mapped[int] = mapped_column()
    
    course: Mapped[str] = mapped_column(
        String(100)
    )