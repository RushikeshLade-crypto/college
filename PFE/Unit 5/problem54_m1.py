#Function to check if a number is even or odd
def even_or_odd(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"
num = int(input("Please enter number: "))
result = even_or_odd(num)
print(f"{num} is {result}")