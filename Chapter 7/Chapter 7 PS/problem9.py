# 9. Write a program to print the following star pattern.
# ***
# * *
# ***

n = int(input("Enter a number : "))

for i in range(1, n + 1):

    if(i == 1 or i == n): # first and last row
        print("*" * n)

    else:
        print("*", end="")
        print(" " * (n - 2), end="")
        print("*")