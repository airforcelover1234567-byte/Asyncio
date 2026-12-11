import asyncio

async def first(name,delay):
    print(f"{name} has started")
    await asyncio.sleep(delay)
    print(f"{name} has finished")

async def loop(delay):
    for i in range(delay):
        print(i)

async def main():
    await asyncio.gather(
        first(name,delay),
        loop(1000000)
    )

name=str(input("Enter the name of the task: "))
delay=int(input("Enter delay: "))
asyncio.run(main())