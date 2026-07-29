# The for loop runs normally
# After finishing the loop, the else block runs
# BUT if you use break, the else will NOT run

for i in range(5):
    print(i)
   
else:
    print("Loop finished successfully")
    
    
    
Friends = ["ali","sham","sami"];

# search = "sayyam";
search = input("Enter Name for Searching ....");

for i in Friends:
    if(i == search):
        print("Founded")
        break
else:
    print("Not Founded")