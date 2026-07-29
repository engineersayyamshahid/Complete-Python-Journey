# Multi Inheritance 👨‍👦
# Meaning: more than One class can reuse another class's features

class Employee: 
    company = "ITC"
    def __init__(self, name, language, salary=50000): # Added default salary to prevent errors
        self.name = name
        self.language = language    
        self.salary = salary

    def show(self):
        print(f"The name of Employee is {self.name} and the salary is {self.salary}")


# Inheritance again
class Coder:
    language = "python"
    def printLanguage(self):
        print("Out of all languages here is your language {self.language}")

    
# Inheritance is done here
class Programmer(Employee,Coder):
    company = "ITC Infotech"
    
    def showLanguage(self):
        print(f"The Company name is {self.company}. And Employee name is {self.name} and he is good with {self.language} Language")
        


        
# 1. Creating an Employee
a = Employee("Aliyan", "AI")
print(a.company)  
a.show()        

# 2. Creating a Programmer (inherits from Employee)
b = Programmer("sayyam", "python")
print(b.company)  
b.showLanguage()  

b.printLanguage()