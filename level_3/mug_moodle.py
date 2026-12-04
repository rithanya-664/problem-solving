def calculate_mug(arr):
    res = 0
    sum = 0 
    for i in range(len(arr)):
        x = arr[i].split()
        if len(x)==0:
            continue    
        if x[0]=='M':
            res = 500 * int(x[1])
        elif x[0]=='J':
            res = 3000 * int(x[1])
        elif x[0]=='T':
            res = 1500 * int(x[1])
        elif x[0]=='P':
            res== 10 * int(x[1])       
        sum = sum + res        
    return(sum)

arr = ["M 3", "J 1", "T 2"]
arr = ["",""]
total = calculate_mug(arr)
print(total)


