# Types Of Loops In Python
# Primarily there are two types of loops in python.
# while loops
# for loops

  # syntax of loop

# while (condition): # The block keeps executing until the condition is true
#  #Body of the loop

i1=0
while(i1<=5):
    print(f"the value of i is :{i1}")
    i1=i1+1 # we cant use a i++ in python 

    print("\n")


# while loop for a list
l = [1, "Harry", False, "This", "Rohan", "Shubham", "Shubhi"]
i2= 0
while(i2<len(l)):
    print(l[i2])
    i2 +=1

    print("\n")


#  for loops
# Python FOR LOOP (Short Notes)

# for = Repeat
# in = Take values from
# variable = Current value
# range() = Creates numbers

# # Syntax
# for variable in data:
#     # code

# Example

for i in range(5):
    print(i)

# range(5) -> 0 1 2 3 4

# i becomes:
# 0
# 1
# 2
# 3
# 4
print("\n")

# here range is use for a 
l = [1, 7, 8]
for item in l: 
 print(item) # prints 1, 7 and 8

#  for <temporary_variable> in <data>:  here data is list tuple set and other more things 
