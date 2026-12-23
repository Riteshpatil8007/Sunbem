#Use filter() to create a list of even numbers from a given list.
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = lambda n : n %2==0
even_list = list(filter(even,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {even_list}")
