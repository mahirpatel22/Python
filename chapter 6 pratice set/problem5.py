# 5. Write a program which finds out whether a given name is present in a list or not.
# in  a python anything is present in particular item so use  in  keywords
l = ["peter", "parker", "tom", "tobey"]

name = input("Enter your name: ")

if(name in l):
    print("Your name is in the list")
else:
    print("Your name is not in the list")