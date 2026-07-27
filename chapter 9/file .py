'''
a = "a very long string with emails"

emails = []
3 seconds
'''

f = open("file.txt", "r") # r is say reading
data = f.read()
print(data)
f.close() # it is not mandatory but good habit to use


# for a write 
str = "hello i am peter parker"
f= open("write.txt","w")
f.write(str)
f.close()


f = open("file.txt")
print(f.read())
f.close()

# The same can be written using with statement like this:
with open("file.txt") as f:
    print(f.read())

# You dont have to explicitly close the file