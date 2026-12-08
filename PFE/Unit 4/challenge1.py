#Accept 5 numbers from the user into a list, then calculate and display, sum and average
list = []
sum = 0
for i in range(1,6):
    num = int(input(f"Enter {i} number: "))
    list.append(num)
for i in range(len(list)):
    sum += list[i]
average = sum/len(list)
print(average)
