from pydantic import BaseModel,Field
import asyncio

class Time_Validate(BaseModel):
    time_1:int=Field(...,gt=0)
    time_2:int=Field(...,gt=0)
    time_3:int=Field(...,gt=0)

async def Loop_Task(name,delay):
    print(f"{name} is starting")
    await asyncio.sleep(delay)
    print(f"{name} is Finished")

async def main():
    await asyncio.gather(
        Loop_Task(name_1,time_1),
        Loop_Task(name_2,time_2),
        Loop_Task(name_3,time_3)
    )

name_1=str(input("Enter name of first task: "))
name_2=str(input("Enter name of second task: "))
name_3=str(input("Enter name of third task: "))

time_1=int(input("Enter time of first task: "))
time_2=int(input("Enter time of second task: "))
time_3=int(input("Enter time of third task: "))
user=Time_Validate(time_1=time_1,
                    time_2=time_2,
                    time_3=time_3)

asyncio.run(main())
