num=input("enter a number: ")
sum=0
length=len(num)
for digit in num:
    sum+=int(digit)**length
if sum==int(num):
    print(f"{num} is an armstrong number")
        


'''

        num = input("Enter a number: ")
length = len(num)
total = 0

for digit in num:
    total += int(digit) ** length

if total == int(num):
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is not an Armstrong number")
    '''