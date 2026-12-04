n=int(input())
s=0
while True:
    a=n%10
    n=n//10
    s=s+a
    if n==0:
        print(s)
        break