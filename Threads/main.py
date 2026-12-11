import asyncio
import time

def blocking_io():
    print(f"Blocking.Io started at {time.strftime('%X')}")
    time.sleep(2)
    print(f"Blocking.Io ened at {time.strftime('%X')}")