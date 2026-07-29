# What is a Constructor?
# A constructor is a special function that automatically runs when you create an object.
# Think of it like filling in details when a new student joins a school.
# Real-Life Example
# Imagine a school admission form.
# When a new student joins, you enter:
# Name
# Age
# Class
# Similarly, when an object is created, the constructor stores its initial data.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Ali", 20)

print(student1.name)
print(student1.age)