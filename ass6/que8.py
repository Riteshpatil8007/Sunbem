#Use map() to add 5 to every element in a list

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
five = lambda n : n+5
five_list = list(map(five,list1))
print(f"list1 = {list1}")
print(f"five_list = {five_list}")
