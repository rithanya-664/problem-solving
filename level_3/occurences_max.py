# list = [1,5,3,4,5]
# count = 0
# a = list[0]
# for i in range(len(list)):
#     if list[i]>a:
#         a=list[i]
# for i in range(len(list)):
#     if a==list[i]:
#         count = count + 1
        
# print(count)
 

def max_occ(list):
    count = 0
    a = list[0]
    for i in range(len(list)):
        if list[i]>a:
            a=list[i]
    for i in range(len(list)):
        if a==list[i]:
            count = count + 1

    print(count)

z = [1,5,3,4,5]
max_occ(z)

 

