
# Write a Python program that accepts a three-digit number and checks whether it is an Armstrong number.
# A three-digit number is an Armstrong number if the sum of the cubes of its digits equals the original number.
# Display:

# "Armstrong number" if the condition is satisfied.
# "Not an Armstrong number" if it is not.
# "Invalid input" if the number is not a three-digit number.
# Example:      
# Input: 153
# Output: Armstrong numberSince:
# 1³ + 5³ + 3³ = 153. Write a Python program that takes n as input and uses a while loop to print:
# n, n-2, n-4, ...until the value becomes less than or equal to 0.

'''

n=int(input("enter your three digit number :"))
sum=0
if n >=100 and n <= 999 :
    a=n//100
    b=n%100
    c=b//10
    d=b%10
    e=a**3
    f=c**3
    g=d**3
    sum=e+f+g
    if sum == n :
        print("Armstrong number")
    elif sum != n :
        print("Not an Armstrong number")

    else:
        print("Invalid input")

'''


n=int(input("enter your three digit number :"))
sum=0
if n >=100 and n <= 999 :
    a=n//100
    b=n%100
    c=b//10
    d=b%10
    if a**3 + c**3 + d**3 == n :
        print("Armstrong number")
    elif sum != n :
        print("Not an Armstrong number")
else:
        print("Invalid input")


