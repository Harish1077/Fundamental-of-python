a=input("enter a number: ")
s=0
for i in range (1,int(a)):
    if int(a)%i==0:
        s=s+i
if s==int(a):
    print("perfect number")