# 5. Write a program to find the sum of first n natural numbers using while loop.
i=0
sum =0
n =int(input("enter a number :"))
while(i<=n):
    sum += i
    i= i+1

print(f"the sum is {sum}")