#Program to Update the first set with items that don’t exist in the second set
set1 = {"one","two","three","four","five"}
set2 = ["four","five","six"]
set1.difference_update(set2)
print(set1)