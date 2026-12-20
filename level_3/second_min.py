# Find the Second Smallest Distinct Element
# Problem Statement:

# Write a Python program that accepts a list of integers and finds the second-smallest distinct element without using the built-in min(), max() or sort() functions.

# If there is no second distinct element, print No Second Smallest.
# Input	Expected Output
# [10, 5, 20, 8]	8
# [4, 2, 1, 3]	2
# [5, 5, 2, 2]	5
# [10, 10, 10]	No Second Smallest
# [-5, -2, -10, 0]	-5

def sec_min(arr):
    first = float("inf")
    sec = float("inf")
    for i in range(len(arr)):
        if first > arr[i]:
            sec = first
            first = arr[i]
        elif sec > arr[i] and first != arr[i]:
            sec = arr[i]
    if sec == float("inf"):
        return "No Second Smallest"
    return sec
   

arr = [10,10,10]
result = sec_min(arr)
print(result)