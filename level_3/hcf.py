  
def find_gcd(a,b): 
    if a<b:
        small=a
    else:
        small=b
    gcd=1
    for i in range(1,small+1):
        if a%i==0 and b%i==0:
            gcd=i
    print(gcd)    

find_gcd(12, 18)   # Expected: 6
find_gcd(8, 15)    # Expected: 1 (co-prime)
find_gcd(5, 25)    # Expected: 5 (one is a multiple of the other)
find_gcd(25, 5)    # Expected: 5 (reversed order)
find_gcd(9, 9)     # Expected: 9 (identical numbers)
find_gcd(1, 20)    # Expected: 1 (including 1)
find_gcd(48, 36)   # Expected: 12
