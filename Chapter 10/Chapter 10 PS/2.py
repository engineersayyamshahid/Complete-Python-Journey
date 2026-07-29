# 2. Write a class "calculator" capable of finding square, cube and square root of a number.

class Calculator:
    
    def __init__(self,num):
        self.num = num
        
    def square(self):
        print(f"Square of {self.num} = ",self.num * self.num)
    
    def cube(self):
        print(f"Cube of {self.num} = ",self.num * self.num * self.num)
    
    def square_root(self):
        print(f"Square root of {self.num} =", self.num **1/2)
    

n1 = Calculator(6)
n1.square()
n1.cube()
n1.square_root()