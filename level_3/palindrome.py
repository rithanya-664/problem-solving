# z='abba'
# b=''
# for i in range(len(z)-1,-1,-1):
#    a= z[i]
#    b=b+a 
# if z==b:
#    print("palindrome")
# else:
#    print("not a palindrome")       

def palindrome(z):
    b = ''      
    for i in range(len(z)-1,-1,-1):
        a= z[i]
        b=b+a 
    if z==b:
        print("palindrome")
    else:
        print("not a palindrome")     
name = 'abba'
palindrome(name)    