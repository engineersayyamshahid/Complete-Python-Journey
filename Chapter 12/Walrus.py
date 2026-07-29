# The Walrus Operator (:=) is also called the Assignment Expression. It was introduced in Python 3.8. It lets you assign a value to a variable and use that value in the same expression.

# Syntax-> variable := expression

if(n := len([1,2,3,4,5])) > 3:
    print(f"List is too long ({n} elements, expected <=3)")