#Function to Find the Sum of the Digits of the Number Recursively.
def sum_dig(num):
    if num == 0:
        return 0
    dig = num % 10
    num = num // 10
    return dig + sum_dig(num)
print(sum_dig((num = int(input("Enter Number: ")))))