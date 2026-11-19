from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    age: int = Field(gt=0)
    course: str
    
    
class StudentResponse(Basemodel):
    id: int
    name: str
    age: int
    course: str
    
    model_config = {
        "from_attributes" : True
    }
    
# Dependency Injection is a software design pattern where 
# an object receives the other objects it depends on from 
# the outside, rathe than creating them itself. Instead of 
# a class building its own tools, those tools are handed 
# to it.

# Dependency injection means provideing a function with 
# the resources or services it needs, instead of making 
# the function create those resources itself.