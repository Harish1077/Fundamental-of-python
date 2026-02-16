old_pin="3456"

s=(input("Enter your old pin: "))
if s==old_pin:
    print("enter your new pin ")
    new=(input())    
    print("confirm your new pin")
    confirm=(input())
    if new==confirm:
        old_pin=new
        print("Your pin has been changed successfully.")
    else:
        print("The pins do not match. Please try again.")