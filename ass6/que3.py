#Use map() to multiply each element of a list by 10
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
mul1 = lambda n : n *10
mul1_list = list(map(mul1,list1))
print(f"list1 = {list1}")
print(f"mul_list = {mul1_list}")