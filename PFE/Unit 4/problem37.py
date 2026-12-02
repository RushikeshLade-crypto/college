#program to generate random numbers from 1 to 20 and append them to the list
import random
list = []
for i in range(1,11):
    list.append(random.randint(1,20))
print(list)
