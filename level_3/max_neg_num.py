# Find the Maximum Negative Number in a Mixed List
# Given a list of integers containing both positive and negative numbers, find the largest negative number in the list.

# If there are no negative numbers, print 0.

# Example 1:

# Input:
# numbers = [10, -5, 3, -2, -15, 8]
# Output:
# -2

# Example 2:

# Input:
# numbers = [-10, -25, -3, -18]
# Output:
# -3

# Example 3:

# Input:
# numbers = [10, 20, 5, 30]
# Output:
# 0

# Example 4:

# Input:
# numbers = [-5, 0, 8, -1, 12]

# Output:
# -1






# a = [5,8,-10,-8,10]
# max = float('-inf')
# result = -1
# for i in range(0,len(a)):
#     if a[i]<0:
#         if a[i]>max:
#             max = a[i]
#             result = max
# print(result)


def max_neg(a):
    max = float('-inf')
    result = 0
    for i in range(0,len(a)):
        if a[i]<0:
            if a[i]>max:
                max = a[i]
                result = max
    print(result)  
z = [-5, 0, 8, -1, 12]
max_neg(z)