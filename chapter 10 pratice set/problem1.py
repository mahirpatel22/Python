# 1. Create a class “Programmer” for storing information of few programmers working at
# Microsoft

class programmer :
    def __init__(self ,name,salary,company):
        self.name =name
        self.salary =salary
        self.company = company


peter = programmer("peter ",120000,"blackrock")# in self dosent give nat value because we already give may parameter like name and etc 
parker = programmer("parker",500000,"google")
print(peter.name , peter.company ,peter.salary)# we cant print like print(a) it is bot variable it is object
print(parker.name , parker.company ,parker.salary)

