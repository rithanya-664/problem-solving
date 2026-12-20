# num1 = int(input())
# num2 = int(input())
# c = num1* num2
# if num1 > num2:
#     lcm = num2
# else:
#     lcm = num1
# for i in range(lcm,c+1):
#     if i % num1==0 and i % num2 ==0:
#         lcm = i
#         break
# print(lcm)   

def lcm(a,b):
    c = a*b
    if a>b:
        big=a
    else:
        big=b
    for i in range(big,c+1):
        if i%a==0 and i%b==0:
            lcm=i
            break
    print(lcm)    

lcm(4, 6)     # Expected: 12 (normal numbers with common factors)
lcm(7, 5)     # Expected: 35 (co-prime numbers: LCM is a * b)
lcm(5, 25)    # Expected: 25 (one is a multiple of the other)
lcm(25, 5)    # Expected: 25 (reversed order)
lcm(9, 9)     # Expected: 9  (identical numbers)
lcm(1, 15)    # Expected: 15 (including 1)
lcm(12, 18)   # Expected: 36

