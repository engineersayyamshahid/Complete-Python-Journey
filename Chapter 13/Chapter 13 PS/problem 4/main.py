# 4. Write a program to filter a list of numbers which are divisible by 5.



def divisibleBy5(n):
    if(n%5 == 0):
        return True
    return False

l = [25,10, 4, 7,322,5343,532,4323132,3122]
f = list(filter(divisibleBy5,l))

print(f)