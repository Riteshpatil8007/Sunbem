#From a list of numbers, use 
#filter() to select even numbers, then use map() to square them.
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = lambda n : n %2==0
even_list = list(filter(even,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {even_list}")

sqr1 = lambda even_list : even_list ** 2
sqr1_list = list(map(sqr1,even_list))

print(f"sqr_list = {sqr1_list}")
