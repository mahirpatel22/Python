try:
    a = int(input("Hey, Enter a number: "))
    print(a)#it is show if error is not occur
except Exception as e:
    print(e) # if error occur so this is show 
else:
    print("I am inside else")#it is show if error is not occur
