import random   
'''
generate prime number upto 100
'''
'''def prime(n):
    for n in range(1,101):
        if n>1:
             for i in range(2,n):
                     if(n%i)==0:
                      break
             else:
                 print(n)
n=int(input("Enter a number: "))
prime(n)'''
import random

while True:
    b = random.randint(1, 100)

    for chance in range(3):
        a = int(input("Enter a number: "))

        if a == b:
            print("You got the correct number")
            break
        else:
            print("Try again")

    else:
        print("Sorry! You've used all 3 chances.")
        print("The correct number was:", b)

    choice = input("Do you want to play again? (yes/no): ").lower()
    if choice != "yes":
        print("Thank you for playing!")
        break
