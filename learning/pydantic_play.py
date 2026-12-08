from pydantic import BaseModel,Field

class Person(BaseModel):
    name:str
    age:int
    skills:list[str]
    city: str | None=None
    role:str = Field(description="Current Job Title")

# 1. Good data
p = Person(name="Shwetashwat", age=25, skills=["React", "Python"])
print(p)
print(p.name)
print(p.skills)
print(p.model_dump())      # turns it into a normal Python dict

# 2. Bad data
bad = Person(name="Rahul", age="25", skills="Java")

