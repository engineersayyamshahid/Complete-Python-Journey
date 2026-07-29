# 6. Write a program to calculate the factorial of a given number using for loop.
# 5! = 1 X 2 x 3 x 4 x 5

n = int(input("Enter a number to find factorial : "));
product = 1;
for i in range(1,n+1):
    product = product * i;
    i = i +1;

print(f"The factorial of {n} is {product}")