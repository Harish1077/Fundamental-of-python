'''f = open("file.txt", "a")
f.write("\nThis is a new line")
f.close()'''
f = open("file.txt", "r")
print(f.readline())
print(f.readline())
f.close()
