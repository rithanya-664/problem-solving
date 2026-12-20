def binary_search(arr,target):
    left = 0
    right = len(arr)-1
    result = -1
    while (left<=right):
        mid = (right+left)//2
        if arr[mid]==target:
            result = mid
            break
        elif arr[mid]<target:
            right = mid-1
        else:
            left = mid+1
    print(result)          

binary_search([70, 60, 50, 40, 30, 20, 10], 40)  
binary_search([70, 60, 50, 40, 30, 20, 10], 70)
binary_search([45, 35, 25, 15, 5], 5)
binary_search([16, 14, 12, 10, 8, 6, 4, 2], 12)
binary_search([16, 14, 12, 10, 8, 6, 4, 2], 17)
binary_search([16, 14, 12, 10, 8, 6, 4, 2], 1)
binary_search([20, 10, 0, -10, -20], -10)