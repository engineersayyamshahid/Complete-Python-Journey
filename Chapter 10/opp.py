# Define a class
class Employee:
    name = "Sayyam"
    language = "python"
    salary = 1200000


sayyam = Employee() # object
print(sayyam.name,sayyam.language,sayyam.salary);


# Example 1: Student
class Student:
    
    #constructor function
    def __init__(self,name,age):
        self.name = name
        self.age = age

    # user define function
    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am  {self.age} years Old.")
        
# Creating objects
Student1 = Student("Ali",19)
Student2 = Student("Ahmed",22)

Student1.introduce()
Student2.introduce()


# Example 2: Car
class Car:
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
    
    def Carcolor(self):
        print(f"{self.brand} in {self.color} color. ")
    
    def start(self):
        print(self.brand, "is Starting")
        
    def stop(self):
        print(self.brand, "is stopping")
        
Car1 = Car("Audi","Black")
Car2 = Car("BMW","White")

Car1.start()
Car1.Carcolor()
Car2.stop()


# Example 3: Static Method
class Car:
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color
        
    @staticmethod
    def greet():
        print("Good Morning")
        
    def start(self):
        print(self.brand, "is Starting")
        
    def stop(self):
        print(self.brand, "is stopping")
        
        
Car1 = Car("Audi","Black")
Car2 = Car("BMW","White")

Car1.start()
Car1.greet()
Car2.stop()