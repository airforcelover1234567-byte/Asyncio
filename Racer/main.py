import asyncio

async def race(name,lap_time,has_crashed):
    if has_crashed==True:
        print("You have crashed")
    else:
        print("Race Started")
        await asyncio.sleep(lap_time)
        print("Race FInished")
        return name

async def main():
    async with asyncio.TaskGroup() as tg:
        task1=tg.create_task(race("Rounak",5,True))
        task2=tg.create_task(race("Sounak",3,False))
        task3=tg.create_task(race("Arya",8,False))

        await task2
        await task3
        task1.cancel()
        try:
            await task1
        except asyncio.CancelledError:
            print("The race has been cancelled")

asyncio.run(main())