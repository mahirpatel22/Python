#a=int(input("enter a value")) 
# if we add a string value so it give error code
# like in a website or app see invalid value insentof code crash 
# this can be done by try block 
try:
    a = int(input("Hey, Enter a number: "))
    print(a)

except ValueError as v: # it is show heyy when the valueErrore is occure 
    print("Heyyyy")
    print(v)
    
except Exception as e: # except is show exceptionadd and exception is sow a error in code and e is avriable
    print(e) 

print("Thank You")


# if error is not occur so  a is execute 
# if error is occur so exception handler is a run
