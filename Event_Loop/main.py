from pydantic import BaseModel
import asyncio

async def task(name,delay):
    print("Starting")
    await asyncio.sleep(delay)
    print(f"{name}","Continues after waiting")