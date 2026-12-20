a = ["apple","orange","mango"]
count = 0
for i in range(len(a)):
    if a[i][0]=="a" or a[i][0] =="e" or a[i][0]=="i" or a[i][0]=="o" or a[i][0]=="u":
        count = count + 1
print(count)            


#-----------------------------------------------------------------------------------------------------


a = ["apple","orange","mango"]
for i in range(len(a)):
    if a[i][0]=="a" or a[i][0] =="e" or a[i][0]=="i" or a[i][0]=="o" or a[i][0]=="u":
        print(a[i])            