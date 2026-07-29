# 2. Write a program to input eight numbers from the user and display all the unique numbers (once).

s = set();

n = int(input("Enter number 1 : "));
s.add(n);
n = int(input("Enter number 2 : ")); 
s.add(n);
n = int(input("Enter number 3 : "));
s.add(n);
n = int(input("Enter number 4 : "));
s.add(n);
n = int(input("Enter number 5 : "));
s.add(n);
n = int(input("Enter number 6 : "));
s.add(n);
n = int(input("Enter number 7 : "));
s.add(n);
n = int(input("Enter number 8 : "));
s.add(n);

print(s)