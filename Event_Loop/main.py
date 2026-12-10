from pydantic import BaseModel,Field
import asyncio

class delay_entry(BaseModel):
    delay:int=Field(...,gt=1)

async def task(name,delay):
    print("Starting")
    await asyncio.sleep(delay)
    print(f"{name}","Continues after waiting")

async def main():
    await asyncio.gather(
        task(name=name,delay=delay)
    )

name=str(input("Enter name: "))
delay=int(input("Enter the delay you need in your func: "))

user=delay_entry(delay=delay)
asyncio.run(main())

#Asyncio runs the mai coroutine of the event loop