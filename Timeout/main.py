import asyncio
#TImeout gives a funcion a deadline

async def slow_tool(delay):
    await asyncio.sleep(delay)
    return "Finished"

async def main():
    try:
        async with asyncio.timeout(4):
            ans=await slow_tool(5)
            print(ans)
    except TimeoutError:
        print("The tool took too long")

asyncio.run(main())