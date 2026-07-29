# 3. Create a class 'Employee' and add salary and increment properties to it.
# Write a method 'salaryAfterIncrement' method with a @property decorator with a setter which changes the value of increment based on the salary.

class Employee:
    salary = 234
    increment = 20

    @property
    def salaryAfterIncrement(self):
        return self.salary + (self.salary * self.increment / 100)


# New Salary = Salary + Salary × Increment/100
# Increment = ((New Salary - Salary) / Salary) × 100
    @salaryAfterIncrement.setter 
    def salaryAfterIncrement(self, new_salary):
        self.increment = ((new_salary - self.salary) / self.salary) * 100


e = Employee()

print("Salary:", e.salary)
print("Increment:", e.increment)
print("Salary After Increment:", e.salaryAfterIncrement)

print()

# Change salary after increment
e.salaryAfterIncrement = 300

print("New Increment:", e.increment)
print("New Salary After Increment:", e.salaryAfterIncrement)