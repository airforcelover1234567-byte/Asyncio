import asyncio
import time

def blocking_io():
    print(f"Blocking.Io started at {time.strftime('%X')}")
    time.sleep(2)
    print(f"Blocking.Io ended at {time.strftime('%X')}")

async def main():
    print(f"Main started at {time.strftime('%X')}")

    await asyncio.gather(
        asyncio.to_thread(blocking_io()),
        asyncio.sleep(1)
    )
    print(f"Main ended at {time.strftime('%X')}")
asyncio.run(main())