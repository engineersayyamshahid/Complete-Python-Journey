# 5. Write a program which finds out whether a given name is present in a list or not.

name = input("Enter Name to checkout ?");
names = [
    "sayyam",
    "aliyan",
    "sham"
];

name = name.lower();


if name in names:
    print("Present");
else:
    print("Not Present");    
