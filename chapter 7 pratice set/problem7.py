# Write a program to print the following star pattern.
# *
# ***
# ***** for n = 3
n = int(input("Enter the number: "))
for i in range(1, n+1):
    print(" "* (n-i), end="")
    print("*"* (2*i-1), end="")
    print("")

  
# "*" * i   → Repeat the star i times.

# end=""    → Stay on the same line.

# end="\n"  → Go to the next line (default).