# n= int(input())
# output = 1
# for i in range(n,0,-2):
#     output = output * i
# print(output)

def multiplication(n):
    output = 1
    for i in range(n,0,-2):
        output= output * i
    return(output)
print(multiplication(int(input())))        