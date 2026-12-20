def first_and_last(arr, target):
    # Find First Occurrence
    left = 0
    right = len(arr) - 1
    first = -1
    while(left <= right):
        mid = (left + right) // 2
        if arr[mid] == target:
            first = mid
            right = mid - 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    # Find Last Occurrence
    left = 0
    right = len(arr) - 1
    last = -1
    while(left <= right):
        mid = (left + right) // 2
        if arr[mid] == target:
            last = mid
            left = mid + 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    print("First:", first)
    print("Last:", last)

first_and_last([10, 20, 20, 20, 30, 40], 20)
