#Accept 5 numbers from the user into a list, then calculate and display
list = []
sum = 0
for i in range(1,6):
    num = int(input(f"Enter {i} number: "))
    list.append(num)
sum(list)
average = sum/len(list)
print(average)
