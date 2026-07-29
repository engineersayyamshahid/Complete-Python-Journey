# 1. Write a program to find the greatest of four numbers entered by the user.

n1 = int(input("Enter 1 number : "));
n2 = int(input("Enter 2 number : "));
n3 = int(input("Enter 3 number : "));
n4 = int(input("Enter 4 number : "));

if(n1>n2 and n1>n3 and n1>n4):
    print("1 is Greater : ",n1)
elif(n2>n1 and n2>n3 and n2>n4):
    print("2 is Greater : ",n2)
elif(n3>n1 and n3>n2 and n3>n4):
    print("3 is Greater : ",n3)
elif(n4>n1 and n4>n2 and n4>n3):
    print("4 is Greater : ",n4)
else:
    print("Enter Valid Number");