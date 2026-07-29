# 2. Write a program to find out whether a student has passed or failed if it requires a total of 40% and at least 33% in each subject to pass. Assume 3 subjects and take marks as an input from the user.

# mark1 = int(input("Enter Marks 1 : "))
# mark2 = int(input("Enter Marks 2 : "))
# mark3 = int(input("Enter Marks 3 : "))


mark1 = int(input("Enter Marks 1: "))
mark2 = int(input("Enter Marks 2: "))
mark3 = int(input("Enter Marks 3: "))

# Calculate percentage
total_percentage = (mark1 + mark2 + mark3) / 300 * 100

# Check pass/fail
if total_percentage >= 40 and mark1 >= 33 and mark2 >= 33 and mark3 >= 33:
    print("You are PASSED:", total_percentage, "%")
else:
    print("You are FAILED, Try again Next Year:", total_percentage, "%")
    
    
    
    
    
    
    
