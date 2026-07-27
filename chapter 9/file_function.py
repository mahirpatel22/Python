f = open("file.txt")
# We can also use f.readline() function to read one full line at a time.

# all line print using this code 
line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()

f.close()




