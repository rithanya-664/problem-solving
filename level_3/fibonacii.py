n=5
n1=0
n2=1
for i in range(n):
    print(n1,end = '')
    n = n2 + n1 
    n2 = n1
    n1 = n



def fibonacii(n):
    n=5
    n1=0
    n2=1
    for i in range(n):
        print(n1,end = '')
        n = n2 + n1
        n2 = n1
        n1 = n
    return n
num = (int(input()))    
fibonacii(num)