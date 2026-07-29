# @property lets you access a method like an attribute.
# Encapsulation: We can't see the implement details kaya hai
# We can save or hide the encapsulation details from the user is known as Abstraction

class Employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The Class Attribute value of  a is : {cls.a}")
        
    @property
    def name(self):
        return f" {self.fname} {self.lname}"
    
    @name.setter
    def name(self,value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]
        
e = Employee()
e.a = 45
e.show()

e.name = "Sayyam Shahid"
print(e.fname,e.lname)


