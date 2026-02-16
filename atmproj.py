'''
Dictionary we can use string tuple and integer as key,key should not be duplicate and mutable
'''
'''
Dictionary we can use string tuple and integer as key,key should not be duplicate and mutable
'''
HDFC_sen={
    "name":"Harish Sen",
    "age":"25",
    "account_no":"1234567890",
    "balance":500000,
    "mobile_no":"9876543210",
    "ATM_pin":"1234"
}

transactions=[]

ss=input("Enter your pin: ")
if ss==HDFC_sen['ATM_pin']:
    while True:
        print("1. View Balance")
        print("2. Change PIN")
        print("3. Withdraw Money")
        print("4. Deposit Money")
        print("5. View Transaction History")
        print("6. Exit")

        choice=input("Enter your choice: ")

        if choice=='1':
            print("Your balance is:",HDFC_sen['balance'])
            transactions.append("Balance checked")
            
        elif choice=='2':
            new=input("Enter your new pin: ")
            confirm=input("Confirm your new pin: ")
            if new==confirm and new.isdigit() and len(new)==4:
                HDFC_sen['ATM_pin']=new
                print("Your pin has been changed successfully.")
                transactions.append("ATM PIN changed")
            else:
                print("The pins do not match or PIN is invalid.")

        elif choice=='3':
            withdraw_amount=int(input("Enter amount to withdraw: "))
            if withdraw_amount>=1000 and withdraw_amount%100==0:
                if withdraw_amount<=HDFC_sen["balance"]:
                    HDFC_sen["balance"]-=withdraw_amount
                    print("Please collect your cash.")
                    print("Remaining balance:",HDFC_sen["balance"])
                    transactions.append("Withdrawn amount: "+str(withdraw_amount))
                else:
                    print("Insufficient balance")
            else:
                print("Minimum withdrawal is 1000 and amount must be multiple of 100")

        elif choice=='4':
            deposit_amount=int(input("Enter amount to deposit: "))
            if deposit_amount>0:
                HDFC_sen["balance"]+=deposit_amount
                print("Amount deposited successfully.")
                print("Updated balance:",HDFC_sen["balance"])
                transactions.append("Deposited amount: "+str(deposit_amount))
            else:
                print("Invalid deposit amount")

        elif choice=='5':
            if len(transactions)==0:
                print("No transactions yet")
            else:
                print("Transaction History:")
                for t in transactions:
                    print(t)

        elif choice=='6':
            print("Thank you for using HDFC ATM")
            break

        else:
            print("Invalid choice")
else:
    print("Incorrect PIN")



        
                




'''if ss==HDFC_sen['ATM_pin']:
    print("enter your new pin ")
    new=(input())    
    print("confirm your new pin")
    confirm=(input())
    if new==confirm:
        HDFC_sen['ATM_pin']=new
        print("Your pin has been changed successfully.")
else:
    print("The pins do not match. Please try again.")'''
