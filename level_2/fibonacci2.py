n = int(input())
n_2=1
n_1=0
if n>=2:
    for i in range(1,n+1):
        n=n_2+n_1
        n_2=n_1
        n_1=n
        print(n,end=" ")
elif n==0:        
    print("0")
elif n==1:
        print("1")

