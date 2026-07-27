# 1. Write a program using functions to find greatest of three numbers.



def greatest_number(a,b,c):
    if(a>b and a>c):
        print("a is greatest")
    if(b>a and b>c):
            print("b is greatest")
    if(c>b and c>a):
            print("c is greatest")
    
ans = greatest_number(10,20,3)
ans = greatest_number(43,20,3)
ans = greatest_number(167,453,9)
ans = greatest_number(10,20,89)
