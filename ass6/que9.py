#Use map() to calculate the cube of each number in a list
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cube = lambda n : n ** 3
cube_list = list(map(cube,list1))
print(f"list1 = {list1}")
print(f"cube_list = {cube_list}")
