# 2. Write a python program using function to convert Celsius to Fahrenheit.


def f_to_c(f):
    return 5*(f-32)/9
# here we take input form user 
# this all function like this f_to_c(f) store in a c variable
# this variable we use as a function call
f = int(input("Enter temperature in F: ")) # USER CAN ENTER A VALUE 
c = f_to_c(f)
print(f" THE VALUE OF C IS {c}")

