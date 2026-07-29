# 2. Write a python program using function to convert Celsius to Fahrenheit.
# c = 5 * (f - 32)/9

def CelToFahr(f):
        c = 5 * (f - 32)/9;
        print(f"{f} Fahrenheit = {c} Celsius")

f = int(input("Enter Fahrenheit "))
CelToFahr(f)