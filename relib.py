'''import re
gmail ="@nigga2.com"
so=re.findall("@.*",gmail)
this=re.search("@.*",gmail)
print(so)
print(this) '''
def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)    
a=int (input("Enter a number: "))
Res=fact(a)
print(Res)
    