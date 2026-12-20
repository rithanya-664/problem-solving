# Implement Binary search and print the number of comparisons done to find the element. 
# Assume you start the comparison from the middle element.
# For example:

# Test Case	                                            Result
# binary_search([10, 20, 30, 40, 50, 60, 70], 40)	Position: 3      Comparisons: 1
# binary_search([2, 4, 6, 8, 10, 12, 14, 16], 17)	Position: -1     Comparisons: 4


# nums = [1,2,3,4,15,18,21,34]
# k = int(input())
# l = len(nums)
# left = 0
# right = l-1
# result = -1
# count = 0
# while left <= right:
#   mid = left + (right - left)//2
#   count = count+1
#   if k==nums[mid]:
#     result = mid
#     break
#   elif k < nums[mid]:
#     right = mid -1
#   else:
#     left = mid + 1
# print("index value:",result)
# print("comparison_count:",count)


def binary_search(arr,target):
    left = 0
    right = len(arr)-1
    result = -1
    count=0
    while(left<=right):
        mid = (left+right)//2
        count=count+1
        if arr[mid]==target:
            result = mid
            break
        elif arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    print("Position:",result)
    print("Comparisons:",count)

binary_search([], 10)
binary_search([10], 10)
binary_search([10, 20, 30, 40, 50], 30)
binary_search([10, 20, 30, 40], 10)
binary_search([2, 4, 6, 8, 10, 12, 14, 16], 1)
binary_search([2, 4, 6, 8, 10, 12, 14, 16], 20)
binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 15)                