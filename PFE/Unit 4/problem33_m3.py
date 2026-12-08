#Program to find largest number in the list. Method 3
arr = [10, 25, 5, 40, 15]
largest = arr[0]
for num in arr:
    if num > largest:
        largest = num
print("Largest number:", largest)