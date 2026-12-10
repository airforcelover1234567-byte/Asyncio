import asyncio

async def Loop(value):
    for i in range(value):
        print(i)
    await asyncio.sleep(value-2)
    print("The loop is complete")

async def Dloop(value_2,value_3):
    for i in range(value_2):
        for j in range(value_3):
            print(i,j)
    print("The loop in finished")

async def main():
    first_task=asyncio.create_task(Loop(value))
    second_task=asyncio.create_task(Dloop(value_2,value_3))
    await first_task

value=int(input("Enter a value: "))
value_2=int(input("ENter value 2: "))
value_3=int(input("Enter value 3: "))
