class Employee:
    a = 1
    
class  Programmer(Employee):
    b = 3
    
class Manager(Programmer):
    c = 3
    
o = Employee()
print(o.a)
# print(o.b) # error because employee have not access of b

o = Programmer()
print(o.a,o.b)

o = Manager()
print(o.a,o.b,o.c)