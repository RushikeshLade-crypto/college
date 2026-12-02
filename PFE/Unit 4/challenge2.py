#reverse a list without using the build-in reverse() method or slicing.
list = ["A","B","C","D"]
list2 = []
for i in range(len(list)-1,-1,-1):
    list2.append(list[i])
print(list2)
