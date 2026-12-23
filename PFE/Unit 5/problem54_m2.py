#Function to check if a number is even or odd. Method 2
def even_or_odd(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"
result = even_or_odd(num=6)
print(f"{result}")