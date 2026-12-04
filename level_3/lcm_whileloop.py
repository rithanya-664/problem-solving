# Debugging question:

# The following Python program is intended to find the LCM (Least Common Multiple) of two positive integers. However, it contains 3 logical errors. Identify and correct them.
# num1 = int(input())
# num2 = int(input())
# if num1 > num2:
#     lcm = num2
# else:
#     lcm = num1
# while True:
#     if lcm % num1 == 0 and lcm % num2 != 0:
#         break
#     lcm += 1
# print(lcm)
# Test cases
# Input
# Expected output
# 4, 6 12
# 3, 5 15
# 7, 7 7
# 2, 8 8


num1 = int(input())
num2 = int(input())
if num1 > num2:
    lcm = num1
else:
    lcm = num2
while True:
    if lcm % num1 == 0 and lcm % num2 == 0:
        break
    lcm += 1
print(lcm)