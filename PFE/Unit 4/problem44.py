#Program to sort (ascending and descending) a dictionary by value
d = {"A": 30, "B": 10, "C": 20}

items = list(d.items())

for i in range(len(items)):
    for j in range(i + 1, len(items)):
        if items[i][1] > items[j][1]:
            items[i], items[j] = items[j], items[i]

print("Ascending:", dict(items))
print("Descending:", dict(items[::-1]))