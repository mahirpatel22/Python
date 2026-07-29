class Employee: 
    language = "Python" # This is a class attribute
    salary = 1200000
# this is a construer 
    def __init__(self, name, salary, language): # dunder method which is automatically called
        self.name = name # name value is save in self.name 
        self.salary = salary
        self.language = language
        print("I am creating an object")
 
 
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")


harry = Employee("Harry", 1300000, "JavaScript") 
# harry.name = "Harry"
print(harry.name, harry.salary, harry.language)

# When an object is created, the constructor (__init__) is called automatically by Python.