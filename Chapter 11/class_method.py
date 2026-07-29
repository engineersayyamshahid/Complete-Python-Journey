# 1. Class Method (@classmethod)
# A class method works with the class itself, not with a specific object (instance).
# It takes cls as its first parameter instead of self.

class Employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The Class Attribute value of  a is : {cls.a}")
        
e = Employee()
e.a = 45

e.show()