"""
Given n, find the sum of the first n even numbers.

Input: 5
Output: 30
2 + 4 + 6 + 8 + 10
"""

n=int(input(""))
sum=0
for i in range(2,n+1,+2):
    sum= sum+ i
print(sum)    