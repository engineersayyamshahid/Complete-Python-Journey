# In simple words:
# Operator overloading allows us to use normal operators with objects by defining how those operators should behave.


class Number:
    def __init__(self, n):
        self.n = n
    
    def __add__(self, num):
            return self.n + num.n
        

n = Number(1)
m = Number(2)
    
print(n + m)