# Raising Exceptions in Python (raise)
# The raise keyword is used to manually create (raise) an exception when a certain condition is met.
# It helps you stop the program and display a custom error message

a = int(input("Enter a number : "))
b = int(input("Enter a second number : "))
if b == 0:
    raise ZeroDivisionError("Hey our program is not meant to divide numbers by zero")
print(f"The Division of a/b is {a/b}")


# Example
password = input("Enter password: ")

if len(password) < 8:
    raise ValueError("Password must be at least 8 characters long.")

print("Password accepted.")