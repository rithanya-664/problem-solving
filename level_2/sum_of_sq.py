'''
Given a number n, find the sum of the squares of the first n natural numbers (1², 2², 3², ... n²).
Input: 4
Output: 30
(Explanation: 1 + 4 + 9 + 16 = 30)
'''

n= int(input())
sum=0
for i in range(1,n+1):
    a= i**2
    sum=sum+a
print(sum)    