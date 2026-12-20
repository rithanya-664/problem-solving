# s = 'hello'
# b = ''
# for i in range(len(s)-1,-1,-1):
#     a = s[i]
#     b = b+a
# print(b)

def rev(s):
    b = ''
    for i in range(len(s)-1,-1,-1):
        b = b+s[i]
    print(b)
z='hello hi'
rev(z)    