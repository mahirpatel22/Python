# 8. Write a program to make a copy of a text file “this.txt”.

  # THIS IS A  FILE READ 
with open("this.txt") as f:
    content = f.read()
# all content is file is read that is write in a new file 
with open("this_copy.txt", "w") as f:
    f.write(content) # content is a sentence of a this.txt