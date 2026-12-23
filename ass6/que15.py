#Use filter() to extract positive numbers from a list
list1 = [10, 200, 30, -40, 50, -600, 70, 80, 9, 100]
pos= lambda n : n>0
pos_list = list(filter(pos,list1))
print(f"list1 = {list1}")
print(f"pos_list = {pos_list}")
