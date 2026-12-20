# Search in an Array of Strings:
# Given an array of strings arr and a string s, check whether s is present in arr. 
# Print True if it is present and False otherwise.

# a = 'rithu'
# b = 't'
# for i in range(0,len(a)):
#     if a[i] == b:
#         print('True')

def strr(a,b):
    count = 0
    for i in range(0,len(a)):
        if a[i] == b:
            print('True')
            count = count +1
    if count ==0:
        print('false')    
z = 'rithu'
y = 'o'
strr(z,y)


     