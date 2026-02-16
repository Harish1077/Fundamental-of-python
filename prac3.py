'''
num=int(input("Enter a number: "))
if num > 1:
    if num % 2 == 0:
        print("not prime number")
    else:
        print("prime number")
'''
for num in range(1,101):
    if num > 1:
        for i in range (2,num):
            if (num % i) == 0:
                break
        else:
            print(num)