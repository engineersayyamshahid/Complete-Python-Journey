# 11. Write a python program to rename a file to "renamed_by_python.txt.

with open("11.txt") as f:
    content = f.read()

with open(f"rename_11.txt" ,"w") as f:
    f.write(content)