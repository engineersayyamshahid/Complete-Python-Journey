# 5. Write a program to find the maximum of the numbers in a list using the reduce function.
from functools import reduce

l = [21,42312,32,231,42]

def greater(a,b):
    if a>b:
        return a 
    return b

print(reduce(greater,l))