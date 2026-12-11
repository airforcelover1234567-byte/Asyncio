import asyncio
#TImeout gives a funcion a deadline

async def slow_tool(delay):
    await asyncio.sleep(delay)
    return "Finished"

async def main():
    try:
        async with asyncio.timeout(4) as tm:
            delay=int(input("Enter the delay you need: "))
            if 5<delay<7:
                tm.reschedule(delay)
            ans=await slow_tool(delay)
            print(ans)
    except TimeoutError:
        print("The tool took too long")

asyncio.run(main())