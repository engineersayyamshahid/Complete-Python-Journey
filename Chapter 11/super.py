# The super() keyword in Python is used to access and call constructor methods from a parent class (superclass) inside a child class (subclass).
class Employee:
    
    def __init__(self, ):
        print("Constructor of Employee")
    a = 1
        
class Programmer(Employee):
    
    def __init__(self, ):
        print("Constructor of Programmer")
    b = 2
        
class Manager(Programmer):
    
    def __init__(self, ):
        super().__init__() # this is used to inhritance constuctor function
        print("Constructor of Manager")
    c = 1
        
# o = Employee()
# print(o.a)
# o = Programmer()
# print(o.b)
o = Manager()
print(o.a,o.b,o.c)



