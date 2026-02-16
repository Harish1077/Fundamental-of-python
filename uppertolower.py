a=input("Enter a sentence:")
empty=""
for ch in a:
    if ch.isupper():
        empty+=ch.lower()
    else:
        empty+=ch.upper()
print(empty)