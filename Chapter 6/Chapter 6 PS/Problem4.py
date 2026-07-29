# Write a program to find whether a given username contains less than 10 characters or not

name = input("Enter Username To Count characters Less than 10 or not ? ");

if(len(name) < 10):
    print(f"{name} characters Less than 10");
else:
    print("Characters are above than 10 ");