# s = 'hello'
# b = ''
# for i in range(len(s)-1,-1,-1):
#     a = s[i]
#     b = b+a
# print(b)

def rev(s):
    b = ''
    for i in range(len(s)-1,-1,-1):
        a = s[i]
        b = b+a
    print(b)
z='hello'
rev(z)    