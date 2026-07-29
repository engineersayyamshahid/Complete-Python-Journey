# 4. Write a class 'Complex' to represent complex numbers, along with overloaded operators '+' and '*' which adds and multiplies them.

class Complex:

    def __init__(self, r, i):
        self.r = r
        self.i = i

    # Overload +
    def __add__(self, other):
        return Complex(self.r + other.r,self.i + other.i)

    # Overload *
    def __mul__(self, other):
        r = self.r * other.r - self.i * other.i
        i = self.r * other.i + self.i * other.r
        return Complex(r, i)

    # Print the object nicely
    def __str__(self):
        return f"{self.r} + {self.i}i"


c1 = Complex(3, 2)
c2 = Complex(5, 7)

print("Addition:", c1 + c2)
print("Multiplication:", c1 * c2)