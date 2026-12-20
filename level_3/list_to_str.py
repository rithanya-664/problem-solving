a = ["This","is","python"]
res =""
for i in range(len(a)-1):
    res = res + a[i] + " "
res= res + a[-1]
print(res)