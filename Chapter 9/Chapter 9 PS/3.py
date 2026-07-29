# 3. Write a program to generate multiplication tables from 2 to 20 and write it to the different files. Place these files in a folder for a 13 year old.

# def generateTable(n):
#     table = ""
#     for i in range(1,11):
#         table += f"{n} * {i} = {i*n}\n"

#     with open(f"3Tables/table_{n}","w") as f:
#         f.write(table)

# for i in range(2,21):
#     generateTable(i)


def gernateTable(n):
    table = ""
    for i in range(1,11):
        table += f"{n} X {i} = {i*n}\n"
        
    with open(f"3Tables/table_{n}","w") as f:
        f.write(table)


for i in range(1,21):
    gernateTable(i)