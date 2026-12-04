'''
Write a Python program that takes a number as input from the user and counts the total number of digits in the number.
Example Input: Enter a number: 78645
Example Output: Total number of digits: 5
'''

n=int(input())
count=0
while n!=0:
    n=n//10
    count=count+1
print(count)    

