# a= int(input())
# b= int(input())
# t1,t2 = a,b
# while b>0:
#     r = a % b
#     a = b
#     b = r
# gcd = a
# lcm = (t1*t2)//gcd
# print(gcd)
# print(lcm)    


def find_hcf(a,b):
    while b > 0:
        r = a % b 
        a = b
        b = r
    return a
a= int(input())
b= int(input())
t1 = a
t2 = b
hcf = find_hcf(a,b)
lcm = (t1*t2)//hcf
print(hcf)
print(lcm)    