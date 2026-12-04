'''
Given three numbers, find the sum of the two smaller numbers.
Input: 10 25 15
Output: 25
'''

a= int(input())
b= int(input())
c= int(input())
if a>b and a>c:
    print(b+c)
elif b>c and b>a:
    print(a+c)
else:
    print(b+a)    