#Use filter() to create a list of odd numbers from a given list.
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd = lambda n : n%2!=0
odd_list = list(filter(odd,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {odd_list}")
