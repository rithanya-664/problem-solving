# arr = [10,50,20,40,90,60]
# first = float("-inf")
# sec = float("-inf")
# for i in range(len(arr)):
#     if first< arr[i]:
#         sec = first
#         first = arr[i]
#     elif sec < arr[i] and first != arr[i]:
#         sec = arr[i]
# print(sec)   

def sec_max(arr):
    first = float("-inf")
    sec = float("-inf")
    for i in range(len(arr)):
        if first< arr[i]:
            sec = first
            first = arr[i]
        elif sec < arr[i] and first != arr[i]:
            sec = arr[i]
    return(sec)    
             
    # if sec == float("-inf"):
    #     return "No sec max"
      
    # for i in range(len(arr)):
    #     if arr[i] == sec:
    #         return i      #to see index of the second max 

arr = [10,50,20,40,90,60]
# arr = [10,10,10]
result = sec_max(arr)
print(result)





