# Function is a group of statement to perform a sepific task is know as Fuction.

a = 30
b = 50
c = 70
average = a+b+c/3
print(average)

# Avgerage Function
def avg(a,b,c):
   return a+b+c/3; 
print(avg(2,4,5))

# Taking number from user.
def avg():
    a = int(input("Enter 1 number : "))
    b = int(input("Enter 2 number : "))
    c = int(input("Enter 3 number : "))

    average = a+b+c/3;
    print(average)

avg() #function call
