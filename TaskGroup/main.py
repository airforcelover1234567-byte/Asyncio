import asyncio

async def say_after(query,delay):
    await asyncio.sleep(delay)
    print(query)

async def loop1(delay):
    for i in range(delay):
        print("Hello")

async def loop2(delay):
    for i in range(delay):
        print(i)

async def main():
    async with asyncio.TaskGroup() as tg:
        task1=tg.create_task(say_after("Hello",2))
        task2=tg.create_task(say_after("Hi",3))
        task3=tg.create_task(loop1(5))
        task4=tg.create_task(loop2(5))

        print("Process Started")
        await task1
        await task2
        print("Process Finished")
        await task3
        await task4

asyncio.run(main())