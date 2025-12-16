list=[]
num=int(input("Enter number of elements:"))
for i in range(num):
    element=int(input("Enter element:"))
    list.append(element)    
    
listresult=[]
listresult.append(list[0]) 
listresult.append(list[-1])
print(listresult)  