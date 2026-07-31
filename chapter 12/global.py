a = 89

def fun(): 
    # global a
    a = 3
    print(a)


fun()
print(a)

b = 39

def fact():
    global b 
    b=12  # not write  global b =12
    print(b)


fact()
print(b)
