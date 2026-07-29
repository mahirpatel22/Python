#  Can you change the self-parameter inside a class to something else (say “harry”)? Try
# changing self to “slf” or “harry” and see the effects.

from random import randint

class Train:

    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}") 

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time") 

    def getFare(self, fro, to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222, 5555)}")  


t = Train(12399)
t.book("Rampur", "Delhi")
t.getStatus()
t.getFare("Rampur", "Delhi")
# randint() is a function from the random module.

# It generates a random integer (whole number).

# 222 = Minimum value (included).

# 5555 = Maximum value (included).

# The returned number can be any integer from 222 to 5555.

# Examples:
# 345
# 222
# 1987
# 5555
# 4301

# Every time you run the program, you may get a different number.