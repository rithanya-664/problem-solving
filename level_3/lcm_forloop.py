num1 = int(input())
num2 = int(input())
c = num1* num2
if num1 > num2:
    lcm = num2
else:
    lcm = num1
for i in range(lcm,c+1):
    if i % num1==0 and i % num2 ==0:
        lcm = i
        break
print(lcm)   