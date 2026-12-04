  
def find_hcf(a,b): 
    while b>0:
        r =a % b
        a = b
        b = r
    return a
a = int(input())
b = int(input())
print(find_hcf(a,b))    
