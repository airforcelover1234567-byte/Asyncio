import asyncio

# async def-Creates a coroutine function
#Coroutines-Pacakaged description that python can run later

async def hello():
    return "Hello"

print(asyncio.run(hello()))

#Await-Used inside async functions
#While await is waiting, event loop can tun oother tasks

async def get_username(name)-> str:
    await asyncio.sleep(1)
    return name

async def useranme():
    username=await get_username("Rounak")
    print(username)

asyncio.run(useranme())