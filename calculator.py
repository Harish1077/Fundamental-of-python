num1=input("Enter first number: ")
num2=input("Enter second number: ") 
num3=input("Enter third number: ")
option = input("Enter operation (+, -, *, /): ")
if option=='+':
    print(f"The sum is: {float(num1)+float(num2)+float(num3)}")
elif option=='-':
    print(f"The difference is: {float(num1)-float(num2)-float(num3)}")
elif option=='*':
    print(f"The product is: {float(num1)*float(num2)*float(num3)}")
elif option == '/':
    print("The division is:", num1 / (num2 * num3))
else:
    print("Invalid operation")  
