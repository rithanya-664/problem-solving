def gcd(a,b):
    while b>0:
        r = a%b
        a = b
        b = r
    return(a)
coprimes = gcd(12,24)
if gcd == 1:
    print("co-primes")
else:
    print("not a coprime")    
    