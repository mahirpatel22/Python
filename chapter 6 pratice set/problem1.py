# 1. Write a program to find the greatest of four numbers entered by the user.
a1=int(input("enter a  number :"))
a2=int(input("enter a  number :"))
a3=int(input("enter a  number :"))
a4=int(input("enter a  number :"))

if(a1>a2 and a1>a3 and a1>a4):
    print("a1 is enter a greatest number")
elif(a2>a1 and a2>a3 and a2>a4):
    print("a2 is enter a greatest number")
elif(a3>a1 and a3>a2 and a3>a4):
    print("a3 is enter a greatest number")
else:
    print("a4 is enter a grestest number")
