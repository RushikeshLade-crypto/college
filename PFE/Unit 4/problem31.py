#program to add two lists
elements1 = int(input("Enter number of elements in list 1: "))
elements2 = int(input("Enter number of elements in list 2: "))
list1 = []
list2 = []
for i in range(elements1):
    list1.append(input("Enter element in list 1: "))
for i in range(elements2):
    list2.append(input("Enter element in list 2: "))
result = list1 + list2
print(result)