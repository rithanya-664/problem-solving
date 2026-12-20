# The input values will always be sorted either in asc or desc
nums = [1,2,3,4,15,18,21,34]
# k is integer value
k = int(input())
l = len(nums)
left = 0
right = l-1
result = -1
while left <= right:
  # mid is index value
  mid = left + (right - left)//2   
  if k==nums[mid]:
    result = mid
    break
  elif k < nums[mid]:
    right = mid -1
  else:
    left = mid + 1
print(result)    