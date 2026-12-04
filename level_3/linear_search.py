# key = int(input())
# list = [1,2,3,4,5]
# i = 0
# result = -1
# while i < len(list):
#     if list[i] == key:
#         result = i
#         break
#     else:
#         i=i+1
# print(result)            

# Q) To search for a given number in a list

# def linear_search(list,key):
#     i = 0
#     result = -1
#     while i < len(list):
#         if list[i] == key:
#             result = i
#             break
#         else:
#             i=i+1
#     return result
# key = int(input())
# list = [1,2,3,4,5]
# result = linear_search(list,key)
# print(result)


# Q) for loop, printing index

key = 4
list = [1,2,3,4,5]
result = -1
for i in range(len(list)):
    if key==list[i]:
        result = i
print(result) 
       
            

