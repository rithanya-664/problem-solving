# list = [3,8,12,7,15,20]
# count = 0 
# for i in range(0,len(list)):
#     if list[i]%2 == 0:
#         count = count + 1
#         print(list[i])
# if count==0:
#     print("no even numbers")


def filter(list):
    count = 0 
    for i in range(0,len(list)):
        if list[i]%2 == 0:
            count = count + 1
            print(list[i])
    if count==0:
        print("no even numbers")
a = [3,8,12,7,15,20]
filter(a)        