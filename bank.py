SBI_Debanjan={'Balance':5000,'PIN':1234,'Account_No':9876543210}
with_m=int (input("Enter the amount to withdraw:"))
pin=int(input("Enter your PIN:"))
if pin == SBI_Debanjan['PIN']:
    if with_m >= 1000 and with_m % 100 == 0:
        if with_m<=SBI_Debanjan['Balance']:
            SBI_Debanjan['Balance']-=with_m
            print(f"Please collect your cash. Your remaining balance is {SBI_Debanjan['Balance']}")
        else:
            print("Insufficient balance")    
    else:
        print("Invalid amount. Please enter amount in multiples of 100 and at least 1000.")        
else:
    print("Incorrect PIN")