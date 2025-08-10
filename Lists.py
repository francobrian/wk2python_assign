#Create an empty list called my_list
my_list = []

#append to my_list 10, 20 ,30 ,40

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)
#it will print: [10, 20, 30, 40]

#insert value 15 at second place

my_list.insert(1, 15)
print(my_list)
#it will print: [10, 15, 20, 30, 40]

#extend my_list with another list [50, 60, 70]

my_list.extend([50, 60, 70])
print(my_list)
#it will print: [10, 15, 20, 30, 40, 50, 60, 70]

#removing the last element from my_list

my_list.pop()
print(my_list)
#it will print: [10, 15, 20, 30, 40, 50, 60]

#sort my_list in ascending order

my_list.sort()
print(my_list)
#it will print: [10, 15, 20, 30, 40, 50, 60]

#find and print the index of value 30 in my_list

index_of_30 = my_list.index(30)
print(index_of_30)
#it will print: 3