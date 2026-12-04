'''
Given n, calculate:
 n × (n-2) × (n-4) × ...
 Input: 7
Output: 105
7 × 5 × 3 × 1
'''

n=int(input())
output = 1
for i in range(n,0,-2):
    output = output * i
print(output)