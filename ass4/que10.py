def fun1():
    
    list1 =[1,2,3,1,1,4,5,2,6,7,3,1,2,5,6]
    count=0
    num=int(input("enter the num:"))
    for i in list1:
    # if i== 1 : 
     if i==num :
        count=count+1
    print(f"count of num is=,{count}") 
fun1()     