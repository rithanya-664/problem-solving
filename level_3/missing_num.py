a = int(input())
nums = [1,3,4,5,6,7]
sum1 = 0
sum2 = 0
for i in range(len(nums)):
    sum1 = sum1 + nums[i]
for j in range(1,a+1):
    sum2 = sum2 + j
c = sum2 - sum1
print(c)