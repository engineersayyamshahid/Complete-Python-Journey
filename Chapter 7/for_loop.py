# 2: For loop : repeat statement at specific number of time
for i in range(1,5):
    print(i)
    

# Table Program with for loop
n = int(input("Enter number to print Table? "))
print(f"Table of {n}")

for i in range(1,11):
    print(f"{n} * {i} = {n*i}") #table creation logic
    
    
# Loop Through String
name = "Sayyam"
for ch in name:
    print(ch)
    
    
# Loop Through List
Friends = ["Ali","Qasim","Yousaf","Inshal"]
for n in Friends:
    print(n)


# Print 1 to 100 with gap 4
for i in range(1,100,4):
    print(i)