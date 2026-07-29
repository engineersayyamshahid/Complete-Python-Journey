# 1: While loop : repeat the statement untill the the condition is false
# Repeat until user enters number >= 10
while True:
    i = int(input("Enter a number: "))

    if i < 10:
        print(f"Yes, {i} is less than 10. Try again!\n")
    else:
        print(f"No, {i} is greater than or equal to 10.")
        print("Loop ended.")
        break
    

# While loop program

i = 1;
while(i<=6):
    print("*");
    i = i+1; 
    
# List by while loop : This loop will print the list name one by one.
i = 0
Friends = ["Ali","Qasim","Yousaf","Inshal"];
while (i < len(Friends)):
    print(Friends[i]);
    i = i +1;
