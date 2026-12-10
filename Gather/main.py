import asyncio
from pydantic import BaseModel,Field

async def name_search(name,delay):
    print("Task Started")
    await asyncio.run(delay)
    return name

async def main():
    task1=asyncio.create_task(name_search())

class Validate(BaseModel):
    name1: str
    name2: str
    delay1: int=Field(...,gt=0)
    delay2: int=Field(...,gt=0)

name1=str(input("Enter the name: "))
name2=str(input("Enter the name: "))
delay1=int(input("Enter the first delay: "))
delay2=int(input("Enter the second dealy: "))
user_details=Validate(
    name1=name1,
    name2=name2,
    delay1=delay1,
    delay2=delay2
)