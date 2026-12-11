import asyncio

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    task_1=asyncio.create_task(say_after(1,"Rounak"))
    task_2=asyncio.create_task(say_after(2,"Sounak"))

    await task_1
    await task_2
    print("Tasks Completed")

asyncio.run(main())