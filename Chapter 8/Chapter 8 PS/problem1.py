# 1. Write a program using functions to find greatest of three numbers.

def greater(a,b,c):
    if(a>b and a>c):
        print(f"{a} is Greater ");
    elif(b>a and b>c):
        print(f"{b} is Greater ");
    elif(c>a and c>b):
        print(f"{c} is Greater ");

a = int(input("Enter 1 Number : "))
b = int(input("Enter 2 Number : "))
c = int(input("Enter 3 Number : "))

greater(a,b,c)
