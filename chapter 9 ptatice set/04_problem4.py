# A file contains a word “Donkey” multiple times. You need to write a program which
# replaces this word with ##### by updating the same file.


word = "Donkey"
# open a file 
with open("file.txt", "r") as f:
    content = f.read()
# check donkey word is replace with a #####
contentNew = content.replace(word, "######")
# changes is write in a file 
with open("file.txt", "w") as f:
    f.write(contentNew)