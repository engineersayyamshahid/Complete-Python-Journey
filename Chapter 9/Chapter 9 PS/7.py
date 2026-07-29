# 7. Write a program to find out the line number where python is present from question 6. 

with open("7.txt") as f:
    lines = f.readlines()
    
    lineno = 1
    for line in lines:
        if("python" in line):
            print(f"Yes python is present in {lineno} line.")
            break
        lineno +=1
    else:
        print("No python is in the file.")
    
    
