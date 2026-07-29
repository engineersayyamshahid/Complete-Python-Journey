# Write a python function which converts inches to cms.

def inch_to_cms(inch):
    return inch * 2.54
n = int(input("Enter a value in Inches : "))
print(f"The Corresponding values in cms is : {inch_to_cms(n)}")
    
inch_to_cms(19)