# syntax 
# def function _name ( parameter):
# block of code 

def greet(): #function definition 
    return "hi ,Hello!"


# function call
greet()


# Create a function named greeting.
# 'name' is the input to the function.
def greeting(name):

    # print() only shows the message on the screen.
    # It does NOT give the message back.
    print(f"Hi, Hello! {name}")

# Call the function and pass "Peter".
# The function prints the message.
# But it does not return anything.
a = greeting("Peter")

# 'a' stores the returned value.
# Since the function has no return statement,
# Python stores None in 'a'.
print(a)



# Default Parameter Value

def goodDay(name, ending="Thank you"):
    print(f"Good Day, {name}")
    print(ending)

goodDay("Harry", "Thanks")
goodDay("Rohan") 
# if we give a ending as a default parameter
#so if we give a parameter like thanks so it is return a thanks 
# if we dont give any parameter so it is a give a default parameter like a  thank you 