# Find Elements Present at the Same Index in Two Lists
# Problem Statement:

# Given two lists of equal length, create a new list containing elements that have the same value at the same index in both lists.
# Input	Expected Output
# [1, 2, 3, 4], [1, 5, 3, 8]	[1, 3]
# [10, 20], [30, 40]	[]
# [5, 5, 5], [5, 5, 5]	[5, 5, 5]
# [1, 2, 3], [3, 2, 1]	[2]
# [], []	[]


def find_elements(a,b):
    c=[]
    for i in range(len(a)):
        if a[i] == b[i]:
            c.append(a[i])    
    return(c)
a=[]
b=[]
result = find_elements(a, b)
print(result)        