# 1. Create a Class "Programmer" for storing information of few programmers working at Microsoft.

class Programmer:
    company = "Microsoft"
    print("Microsoft Programmer! \n\n")

    def __init__(self,name,department,salary,address):
        self.name = name
        self.department = department
        self.salary = salary
        self.address = address
        

    def emp_info(self):
        print(f"{self.name} work in {self.company} in {self.department} Department and takes {self.salary}. And lived in {self.address}")
    
# Objects

p1 = Programmer("Sayyam","AI",100000,"Islamabad")
p2 = Programmer("Ali","IT",90000,"Lahore")
p3 = Programmer("Ahmed","Graphics",80000,"Karachi")

p1.emp_info()
p2.emp_info()
p3.emp_info()