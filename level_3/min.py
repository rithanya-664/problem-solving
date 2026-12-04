
def min(list):
    a= list[0]
    for i in range (len(list)):
        if list[i] < a:
            a = list[i]
    return(a)
list = [6,1,2,5]
result = min(list)
print(result)
