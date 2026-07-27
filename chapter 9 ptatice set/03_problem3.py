# Write a program to generate multiplication tables from 2 to 20 and write it to the different
# files. Place these files in a folder for a 13-year-old.

def generateTable(n): # fuction defination
    table = ""
    for i in range(1, 11): # it is write a code of a table to with 2 to mul with 1 to 10
        table += f"{n} X {i} = {n*i}\n"
    
    with open(f"tables/table_{n}.txt", "w") as f: # tables?table is say folder and into a file 
        f.write(table)




for i in range(2, 21): # it is say 2 to 30 table generate
    generateTable(i) # function call