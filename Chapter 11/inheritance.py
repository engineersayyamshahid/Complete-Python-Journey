# Inheritance 👨‍👦
# Meaning: One class can reuse another class's features

class Employee: 
    company = "ITC"
    def __init__(self, name, language, salary=50000): # Added default salary to prevent errors
        self.name = name
        self.language = language    
        self.salary = salary

    def show(self):
        print(f"The name of Employee is {self.name} and the salary is {self.salary}")
        
    
# Inheritance is done here
class Programmer(Employee):
    company = "ITC Infotech"
    
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} Language")
        
# 1. Creating an Employee
a = Employee("Aliyan", "AI")
print(a.company)  # Prints: ITC
a.show()          # Prints: The name of Employee is Aliyan and the salary is 50000

# 2. Creating a Programmer (inherits from Employee)
b = Programmer("sayyam", "python")
print(b.company)  # Prints: ITC Infotech (overridden variable)

# Correct way to call the method on the object 'c'
b.showLanguage()  # Prints: The name is sayyam and he is good with python Language