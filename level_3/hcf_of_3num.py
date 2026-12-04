a = int(input())
b = int(input())
c = int(input())
if a < b and a < c:
    small = a
elif b < c:
    small = b
else:
    small = c
gcd = 1
for i in range(1, small + 1):
    if a % i == 0 and b % i == 0 and c % i == 0:
        gcd = i
print(gcd)