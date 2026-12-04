'''
Given n, find the sum of the first 10 multiples of n.
Input: 5
Output: 275
'''

n=int(input())
sum=0
for i in range(1,11):
    a=n*i
    sum=sum+a
print(sum)    

