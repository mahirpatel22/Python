# 4. Add a static method in problem 2, to greet the user with hello.
class calculator :
    def __init__(self ,n):
        self.n =n

    def square ( self):
        print(f"the square is a {self.n*self.n}")
    @staticmethod
    def greet():
        print("hello world")

    def cube ( self):
        print(f"the cube is a {self.n*self.n * self.n}")

        
    def SquareRoot ( self):
        print(f"the squareRoot is a {self.n**1/2}")

a=calculator(4)
a.cube() # here we are function call so not use print 
a.square()
a.SquareRoot()
a.greet()