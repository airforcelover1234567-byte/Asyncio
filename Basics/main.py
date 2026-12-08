import asyncio

# async def get_data(name):
#     print("Starting", name)
#     await asyncio.sleep(2)
#     print("Finished", name)
#     return name + "data"

# async def main():
#     first,second= await asyncio.gather(
#         get_data("Service A"),
#         get_data("Service B"),
#     )
#     print(first,second)

# asyncio.run(main())

async def first_loop():
    first_no_input=int(input("Enter the first number: "))
    for i in range(first_no_input):
        print(i)

async def second_loop():
    second_no_input=int(input("Enter the second number: "))
    for i in range(second_no_input):
        print(i)

async def total_func():
    await asyncio.gather(
        first_loop(),
        second_loop(),
)
asyncio.run(total_func)