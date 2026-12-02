#Program to find all numbers in range which are perfect squares and sum of all digits in the number is less than 10
import math

start = int(input("Enter start: "))
end = int(input("Enter end: "))
list= []
for i in range(start,end):
    add = i
    sqrt = math.isqrt(i)
    if sqrt*sqrt == i:
        sum = 0
        while i>0:
            digit = i%10
            i = i//10
            sum += digit
        if sum<10:
            list.append(add)
print(list)
            
