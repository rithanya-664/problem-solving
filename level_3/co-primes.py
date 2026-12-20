def co_prime(a,b):
    if a<b:
        small=a
    else:
        small=b
    gcd=1
    for i in range(1,small+1):
        if a%i==0 and b%i==0:
            gcd=i
    if gcd==1:
        print("Its a co_prime")
    else:
        print("Its not a co-prime")     

co_prime(7, 13)    # Expected: Its a co-prime
co_prime(8, 15)    # Expected: Its a co-prime
co_prime(14, 15)   # Expected: Its a co-prime
co_prime(12, 18)   # Expected: Not a co-prime
co_prime(5, 25)    # Expected: Not a co-prime
co_prime(1, 20)    # Expected: Its a co-prime
co_prime(9, 9)     # Expected: Not a co-prime