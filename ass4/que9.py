def fun1():
    
    list1 =[1,2,3,4,5,6]
    
    for i in list1:
        num=int(input("enter the num:"))
        if i==num :
                bool=True 
        else:
                bool=False
        if bool:  
         print("num is present in list ") 
        else :
         print("num is not present in list ")

    
fun1()     