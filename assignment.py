my_list = []
my_list.extend([10, 20, 30, 40])
print(my_list)
list2 = [50, 60, 70]
print(list2)
my_list.extend(list2)
print(my_list)
del my_list[-1]
print(my_list)
list3 = [90, 110, 80]
my_list.extend(list3)
print(my_list)
my_list.sort()
print(my_list)
index = my_list.index(30)
print(index)
