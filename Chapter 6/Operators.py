# 1) Relational Operators (Comparison Operators)
# These compare two values and return True or False.
age = 21

if age >= 18:
    print("You can vote")

#  2) Logical Operators
# Used to combine conditions.
age = int(input("Enter Your Age : "))
citizen = input("Are you Pakistani Citizen y/n : ")

if age >= 18 and citizen.lower() == "y" :
    print("Eligible to vote")
else:
    print("Not Eligible to vote")