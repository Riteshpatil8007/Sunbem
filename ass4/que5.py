def fun1():

    list1 =[1,2,3,4,5]
    smallest= list1[0]
    for  i in range(1,5,1) : 
            if smallest<list1[i]:
                  min=smallest
            else:
                  smallest=list1[i]
    print(f"smallest num is=,{smallest}")   

    
fun1()              