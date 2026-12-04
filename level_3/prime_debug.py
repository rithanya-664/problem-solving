
# 4. Trace and Debug: Prime Number
# The following Python program is intended to check whether a given number is prime. Identify and correct them without changing the overall approach.

num = int(input())
count = 0
for i in range(2, num):
    if num % i == 0:
        count += 1
if count == 2:
   print("Prime")
else:
    print("Not Prime")

# Sample Input 1
# 7
# Sample Output 1
# Prime
# Sample Input 2
# 8
# Sample Output 2
# Not Prime
# Sample Input 3
# -5
# Sample Output 3
# Not Prime
# Sample Input 4
# 1
# Sample Output 4
# Not Prime