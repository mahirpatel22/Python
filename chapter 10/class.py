# A class is a blueprint for creating object.
# An object is an instantiation of a class.
""" 
real life example--> if class is a country
then object is  india ,china ,usa ,russia
"""
# syntax of a class
# lass Employee: # Class name is written in pascal case
#  # Methods & variables

class employee :
    company = "ibm"
    salary = 50000
    name = "peter"
# object syntax :- object name ( here is a ) = class name (herr employee)
a=employee()

print(a.salary,a.name,a.company)
# if we define an instance attribute so it can print instance attribute value not a class value
a.company="abc" # this is an instance attribute 

print( a.company)


b= employee()
print(b.company,b.name,b.salary)
