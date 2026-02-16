#if condition inside a if cod is called a nested if condition
'''theere are three control statemwnt 
   break
   continue
   pass-its is a placeholde where it can hold space for any statement if and else condition are incomplete, it will throwing errors and compile it
'''
num=90
num_2=5
num_3=25
if num>num_2 and num>num_3:
    print(f"{num} is greater")
elif num_2>num and num_2>num_3:
    print(f"{num_2} is greater")
else:
    print(f"{num_3} is greater")
    