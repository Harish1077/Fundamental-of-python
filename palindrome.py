s=input()
empty=""
for ch in s:
    empty=ch+empty
if s==empty:
    print("palindrome")
else:   
    print("not palindrome")