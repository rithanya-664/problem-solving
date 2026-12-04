# n= int(input())
# sum=0
# while n>0:
#     a=n%10
#     sum = sum + a
#     n = n//10
# print(sum)    



def sum_digits(n):
    sum = 0
    while n>0:
        a = n%10
        sum = sum + a
        n= n//10
    return sum    
print(sum_digits(int(input())))  

# n = int(input())
# result = sum_digits(n)  # Stores the answer in 'result'
# print(result)  # Prints the stored answer
