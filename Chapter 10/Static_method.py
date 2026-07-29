# What is a Static Method?
# A static method belongs to the class, not to any particular object.
# It does not use self because it doesn't need object-specific data.
# Real-Life Example
# Imagine a calculator.
# Addition doesn't depend on who is using it.
# 2 + 3 = 5
# Whether Ali or Ahmed uses it, the answer is the same.
# That's why it can be a static method.

# Example 1
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 5))


# Example 2
class School:

    @staticmethod
    def greeting():
        print("Welcome to ABC School!")

School.greeting()


# Example 3
class Student:

    # Constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance Method
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

    # Static Method
    @staticmethod
    def school_name():
        print("ABC Public School")

# Create object
s1 = Student("Ali", 95)

# Instance method
s1.display()

# Static method
Student.school_name()

