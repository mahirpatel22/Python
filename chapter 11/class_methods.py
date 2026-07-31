class Employee:
    a = 1
    
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")

e = Employee()
e.a = 45 # if we use a self so print 45
# because of it give first priority to the instance attribute 
# use of class(cls) we can print a class attributes

e.show()