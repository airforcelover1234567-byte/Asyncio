import asyncio

async def worker():
    try:
        print("Worker has started")
        await asyncio.sleep(2)
        print("Worker has finished")
    except asyncio.CancelledError:
        print("Worker has been cancelled")
        raise

async def main():
    async with asyncio.TaskGroup() as tg:
        task1=tg.create_task(worker())
        await asyncio.sleep(2)
        task1.cancel()
        try:
            await task1
        except asyncio.CancelledError:
            print("Main confirmed the worker has stopped working")
asyncio.run(main())
