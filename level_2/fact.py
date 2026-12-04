n=int(input(""))
fact=1
for i in range(n,0,-1):
    if n==0:
        print("1")
    else:
        fact=fact*i
print(fact)    