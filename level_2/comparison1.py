'''
Write a Python program that takes three numbers and displays whether:
All three numbers are equal.
Exactly two numbers are equal.
All three numbers are different.
'''

a= int(input())
b= int(input())
c= int(input())
if a==b==c:
    print("eq")
elif a==b or a==c or b==c:
    print("exactly 2 r eq") 
else:
    print("diff")      
