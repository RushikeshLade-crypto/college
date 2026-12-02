#Program to Put Even and Odd elements in a List into Two Different Lists.
list = [1,4,6,2,3,11,41,56,23,45,13]
even = []
odd = []
for num in list:
    if num%2==0:
        even.append(num)
    else:
        odd.append(num)
    print(odd)
    print(even)
