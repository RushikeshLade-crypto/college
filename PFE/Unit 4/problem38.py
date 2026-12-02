#Program to remove the duplicate items from a list
numbers = [10,20,10,30,20,40,10]
unique = []
for n in numbers:
    if n not in unique:
        unique.append(n)
print(unique)