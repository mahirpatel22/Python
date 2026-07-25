# 6. Write a program to calculate the factorial of a given number using for loop.
n=int(input("ENTER A NUMBER:"))
fact =1
for i in range(2,n+1): # n+1 is beause range is from it is run 2 to n 
    fact *= i

print(f"factorial is a {fact}")

    