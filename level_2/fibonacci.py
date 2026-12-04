# t=int(input(""))
# if t>=2:
#     n_2 = -1
#     n_1 = 1
#     n=0
#     for i in range(0,t+1):
#         n= n_2 + n_1
#         n_2 = n_1
#         n_1=n
#         print(n,end=" ")

def fib (t):
    if t>=2:
        n_2 = -1
        n_1 = 1
        n = 0
        for i in range(0,t+1):
            n= n_2 + n_1
            n_2 = n_1
            n_1 = n
            print(n,end=" ")
fib(10)
            