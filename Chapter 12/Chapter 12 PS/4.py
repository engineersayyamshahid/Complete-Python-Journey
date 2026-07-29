# 4. Write a program to display a/b where a and b are integers. If b=0, display infinite by handling the 'ZeroDivisionError'.

try:
    a = int(input("Enter a First Number : "))
    
    b = int(input("Enter a Second Number :"))
    
    
    print(f"The a/b is : {a/b}")
except ZeroDivisionError as v:
    print("Infinite")