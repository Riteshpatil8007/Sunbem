def fun1():

    list1 =[5,9,6,1,3]
    largest= list1[0]
    for  i in range(1,5,1) : 
            if largest>list1[i]:
                  max=largest
            else:
                  largest=list1[i]
    print("largest num is=,{largest}")   
    
fun1()              