palindrome = input("")
rev = ""
for i in range(len(palindrome)-1,-1,-1):
    rev = rev+palindrome[i]
if rev == palindrome:
    print("its a palindrome")
else:
    print("not a palindrome")    