#Function to check if a number is even or odd. Method 3
def even_or_odd(num):
    if num % 2 == 0:
        print("even")
    else:
        print("odd")
num = int(input("Please enter number: "))
even_or_odd(num)