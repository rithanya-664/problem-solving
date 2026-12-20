# Find Elements That Are Greater Than Their Corresponding Elements in Another List
# Question: Given two lists of equal length, create a third list containing elements from the first list that are greater than the elements at the corresponding positions in the second list.

# Input:
# list1 = [10, 25, 30, 15, 50]
# list2 = [20, 15, 35, 10, 40]
# Output:
# [20,25,35,15,50]

list1 = [10, 25, 30, 15, 50]
list2 = [20, 15, 35, 10, 40]
list3 = []
for i in range(len(list2)):
    if list1[i] > list2[i]:
        list3.append(list1[i])
    else:
        list3.append(list2[i])
print(list3)          