# Write a program to find whether a given number is prime or not.
n = int(input("Enter number to check Prime or Not ?"));

for i in range(2,n):
    if(n%i==0):
        print("Number is not prime number")
        break
else:
    print("Number is Prime number")