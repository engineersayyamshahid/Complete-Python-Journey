# Write a python program to accept marks of 6 students and display them  in a sorted manner.

numbers = [];

num1 = int(input("Enter 1 Student Marks : "))
numbers.append(num1);
num2 = int(input("Enter 2 Student Marks : "))
numbers.append(num2);
num3 = int(input("Enter 3 Student Marks : "))
numbers.append(num3);
num4 =int(input("Enter 4 Student Marks : "))
numbers.append(num4);
num5 = int(input("Enter 5 Student Marks : "))
numbers.append(num5);
num6 = int(input("Enter 6 Student Marks : "))
numbers.append(num6);

numbers.sort();
print(numbers)