import asyncio

async def get_data(name):
    print("Starting", name)
    await asyncio.sleep(2)
    print("Finished", name)
    return name + "data"

async def main():
    first,second= await asyncio.gather(
        get_data("Service A"),
        get_data("Service B"),
    )
    print(first,second)

asyncio.run(main())
