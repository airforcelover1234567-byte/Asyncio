import asyncio

def menu():
    print("1.Math Agent")
    print("2.Theory Agent")
    print("3.App Agent")

def math_menu():
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")

async def math_agent(operation,num1,num2):
    match operation:
        case 1:
            return num1+num2
        case 2:
            return num1-num2
        case 3:
            return num1*num2
        case 4:
            return num1/num2
        case _:
            print("Enter proper Function")
        
menu()
choice=int(input("Enter your choice: "))
