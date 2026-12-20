# Implement Binary search. 
# For example:

# Test Case	                                            Result
# binary_search([10, 20, 30, 40, 50, 60, 70], 40)	Position: 3      
# binary_search([2, 4, 6, 8, 10, 12, 14, 16], 17)	Position: -1     



def binary_search(arr,target):
    left = 0
    right = len(arr)-1
    result = -1
    while(left<=right):
        mid = (left+right)//2
        if arr[mid]==target:
            result = mid
            break
        elif arr[mid]<target:
            left = mid+1
        else:
            right = mid-1
    print("Position:",result)      

binary_search([10, 20, 30, 40, 50, 60, 70],40)
binary_search([2, 4, 6, 8, 10, 12, 14, 16], 17)
binary_search([],10)
binary_search([-20, -10, 0, 10, 20], -10)
