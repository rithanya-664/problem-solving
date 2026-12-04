# list= [6,1,2,5]
# a= list[0]
# for i in list:
#     if i > a:
#         a = i
# print(a)        


# list = [6,1,2,5]
# a= list[0]
# for i in range (len(list)):
#     if list[i] > a:
#         a = list[i]
# print(a)        


def max(list):
    a= list[0]
    for i in range (len(list)):
        if list[i] > a:
            a = list[i]
    return(a)
list = [6,1,2,5]
result = max(list)
print(result)
