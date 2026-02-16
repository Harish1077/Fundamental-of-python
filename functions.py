'''num=89
num_2=90
def addeven(num,num_2):
    print(num+num_2)
    
addeven(num,num_2)'''


list_1=[1,2,3,4,5]
list_2=[6,7,8,4,5]
new_list=[]
for i in list_1:
    if i not in list_2:
        new_list.append(i)   
    #else:
      #  list_2.remove(i)  
print(new_list+list_2)     