# a = [5,8,-10,-8,10]
# max = float('-inf')
# result = -1
# for i in range(0,len(a)):
#     if a[i]<0:
#         if a[i]>max:
#             max = a[i]
#             result = max
# print(result)


def max_neg(a):
    max = float('-inf')
    result = -1
    for i in range(0,len(a)):
        if a[i]<0:
            if a[i]>max:
                max = a[i]
                result = max
    print(result)  
z = [5,8,-10,-8,10]
max_neg(z)
    