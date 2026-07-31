def myFunc():
    print("Hello world!")
print("hello ")#function call in in a if__name__=="main so it is not show anything 
# above all things are run
if __name__ == "__main__":
    # If this code is directly executed by running the file its present in
    print("We are directly running this code")
    myFunc()
    print(__name__)

    #if __name__ == "__main__": this in only print in current file not import file 