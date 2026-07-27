
# 11. Write a python program to rename a file to “renamed_by_python.txt”.
# read a content of a file old.txt
with open("old.txt") as f:
    content = f.read()
# make anew file renamed_by_python.txt and write a all content of a old.txt in this file 
with open("renamed_by_python.txt", "w") as f:
    f.write(content)