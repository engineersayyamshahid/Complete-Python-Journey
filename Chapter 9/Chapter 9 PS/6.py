# 6. Write a program to mine a log file and find out whether it contains 'python'.

with open("6.txt") as f:
    content = f.read();
    
if("python" in content):
    time = content.count("python")
    print(f"Yes Python is Present {time} time.")
else:
    print("No python is present.")