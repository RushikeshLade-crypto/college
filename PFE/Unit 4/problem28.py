#Program to create and view elements of a list
elements = int(input("Enter number of elements: "))
list = []
for i in range(elements):
    list.append(input("Enter element: "))
print(list)
for name in list:
    print(name)
