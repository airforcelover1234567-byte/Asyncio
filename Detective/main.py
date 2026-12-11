import asyncio
import random

async def investigate(query):
    answers=["Shows a sus record","Shows Muddy Footprints","Nothing","Cameras were disabled"]
    ans_choice=random.choice(answers)
    delay=random.randint(1,10)
    await asyncio.sleep(delay)
    print(f"The investigation revealed {ans_choice}")
    return ans_choice

async def main():
    async with asyncio.TaskGroup() as tg:
        task1=tg.create_task(investigate("Security Room"))
        task2=tg.create_task(investigate("Drawing Room"))
        task3=tg.create_task(investigate("Bed Room"))
        task4=tg.create_task(investigate("Bathroom"))
        clues=await asyncio.gather(
            task1,
            task2,
            task3,
            task4
        )
        print(clues)

asyncio.run(main())