#Use filter() to extract numbers greater than 50 from a list
list1 = [10, 200, 30, 40, 50, 600, 70, 80, 9, 100]
gre= lambda n : n>50
gre_list = list(filter(gre,list1))
print(f"list1 = {list1}")
print(f"sqr_list = {gre_list}")
