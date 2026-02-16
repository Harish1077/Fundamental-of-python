
'''
try is a block of code that will be tested for errors while it is being executed.
exception will take care of the errors it will excute the code in except block if there is an error in try block
'''




try:
    a=int(input("Enter a number: "))
    print(a)
except:
    print("There is an error in the try block")
finally:
    print("This will always execute")