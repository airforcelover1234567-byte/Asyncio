import asyncio

async def download():
    print("Download Started")
    await asyncio.sleep(2)
    print("Download Finished")
    return "file data"

async def main():
    task=asyncio.create_task(download())
    print("I can do other work now")
    await asyncio.sleep(2)
    print("Still doing other work")
    result= await task
    print("Result")

asyncio.run(main())