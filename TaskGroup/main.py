import asyncio

async def say_after(query,delay):
    await asyncio.sleep(delay)
    print(query)

async def main():
    async with asyncio.TaskGroup() as tg:
        task1=asyncio.create_task(say_after("Hello",2))
        task2=asyncio.create_task(say_after("Hi",3))

        print("Process Started")
        await task1
        await task2
        print("Process Finished")

asyncio.run(main())