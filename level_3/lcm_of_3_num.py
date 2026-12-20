def lcm(a,b,c):
    z=a*b*c
    if a>b and a>c:
        big = a
    elif b>c:
        big=b
    else:
        big=c
    for i in range(big,z+1):
        if i%a==0 and i%b==0 and i%c==0:
            lcm = i
            break
    print(lcm)        

lcm(4, 6, 8)  # Expected: 24
lcm(12, 18, 24)  # Expected: 72
lcm(3, 5, 7)  # Expected: 105
lcm(2, 3, 11)  # Expected: 66
lcm(6, 10, 15)  # Expected: 30
lcm(4, 6, 9)  # Expected: 36
lcm(2, 4, 8)  # Expected: 8
lcm(5, 15, 30)  # Expected: 30
lcm(30, 5, 15)  # Expected: 30 (a is largest)
lcm(5, 30, 15)  # Expected: 30 (b is largest)
lcm(5, 15, 30)  # Expected: 30 (c is largest)
lcm(7, 7, 7)  # Expected: 7 (all identical)
lcm(4, 4, 6)  # Expected: 12 (two identical)
lcm(6, 4, 4)  # Expected: 12 (two identical, different order)
lcm(1, 1, 1)  # Expected: 1
lcm(1, 8, 12)  # Expected: 24
lcm(1, 1, 9)  # Expected: 9
