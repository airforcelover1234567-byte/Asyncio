import asyncio

def menu():
    print("1.Math Agent")
    print("2.Research Agent")
    print("3.App Agent")

def retry():
    retry=int(input("Do you want to retry(1.Yes  2.No): "))
    return retry

while retry()==1:
    menu()
    choice=int(input("Enter agent: "))
    retry()