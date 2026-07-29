# Write python funtion to print multiplication table of a given number.

def table(n):
    for i in range(1,11):
     print(f"{n} * {i} : {i * n}")
     
table(3)