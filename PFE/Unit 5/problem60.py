#Create a function named count vowels that accepts a string and returns the number of vowels in the string
def vow_count(sen):
    count = 0
    for ch in sen:
        if ch in "aeiou":
            count += 1
    return count 
print(vow_count(sen=input("Enter string: ")))