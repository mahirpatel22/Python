# 2. Write a class “Calculator” capable of finding square, cube and square root of a number.
class calculator :
    def __init__(self ,n):
        self.n =n

    def square ( self):
        print(f"the square is a {self.n*self.n}")


    def cube ( self):
        print(f"the cube is a {self.n*self.n * self.n}")

        
    def SquareRoot ( self):
        print(f"the squareRoot is a {self.n**1/2}")

a=calculator(4)
a.cube() # here we are function call so not use print 
a.square()
a.SquareRoot()

        
        # a = Calculator(4)

# Calculator = Class
# a = Object (instance) created from the Calculator class.
# 4 = Argument passed to the constructor (__init__).

# Python automatically does this:
# Calculator.__init__(a, 4)

# Here:
# self = a (the current object)
# n = 4

# self.n = n
# Means: Store the value 4 inside the object 'a'.

# After this:
# a.n = 4

# ----------------------------

# Why do we write 'self' in methods?

# self always refers to the object that called the method.

# Example:
# a.square()

# Python automatically converts it into:
# Calculator.square(a)

# So:
# self = a

# ----------------------------

# Why not write 'self.n' as the parameter?

# Wrong:
# def square(self.n):   # ❌ Invalid syntax

# A parameter must be a variable name.
# self.n is an object's attribute, not a parameter.

# Correct:
# def square(self):

# Then access the object's data using:
# self.n

# ----------------------------

# self = Current object
# self.n = Data stored inside the current object

# Think of it like:
# self      -> Which object?
# self.n    -> Which object's number?
