#Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
summ = lambda n1,n2 : n1+n2
summ_list = list(map(summ,list1,list2))
print(f"list1 = {list1}")
print(f"list2 = {list2}")
print(f"summ_list = {summ_list}")
