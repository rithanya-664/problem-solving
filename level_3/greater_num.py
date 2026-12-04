# a = int(input())
# b = int(input())
# c = int(input())
# if a>b and a>c:
#     print(a)
# elif b>c:
#     print(b)
# else:
#     print(c)

def greater(a,b,c):
    if a>b and a>c:
        print(a)
    elif b>c:
        print(b)
    else:
        print(c)
    return(a,b,c)    
a = int(input())
b = int(input())
c = int(input())
greater(a,b,c)                