def main():
    try:
        a = int(input("Hey, Enter a number: "))
        print(a)
        return

        
    except Exception as e:
        print(e) 
        return


    finally:
        print("Hey I am inside of finally")


main()
# finally is show when code run if error is have or not have 
#in function we can return somting so use print so it can show 
# but in a variable we  use print("Hey I am inside of finally")
# it can run if error occure 
# but in function if we not write print(main()) it is also run 
