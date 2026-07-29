# elf refers to the instance of the class. It is automatically passed with a function call from an object
class employee :
    company ="samsung"
    language ="python"

    def getinfo(self):
        print(f"the language is a {self.language} and the company is {self.company}")

    @staticmethod
    def greet() :
        print("good morning ")

a= employee()
a.greet()
a.getinfo() # here it i say employee .getinfo(harry)

 # Class = A blueprint/template to create objects.
# Object = A real instance created from a class.
# Method = A function written inside a class.
# self = Refers to the current object that is using the method.
# We use 'self' so the method knows which object's data to access.
# Without 'self', the method cannot identify which object called it.
# Python automatically passes the current object as 'self'.
# a.getinfo()
# is automatically converted by Python into:
# Employee.getinfo(a)
# Here:
# Employee = Class
# a = Object
# getinfo() = Method
# self = harry   
# so we are pass a object in a self 

# if we use @ staticmethod so we cant use any type o f a self object pas in function parameter 