# Replace Spaces with Hyphens

# Replace all spaces in a string with hyphens.

# Input: "Python is easy to learn"

# Output: "Python-is-easy-to-learn"

a = "Python is easy to learn"
result = ""
for i in range(len(a)):
    if a[i] != " ":
        result = result + a[i]
    elif a[i] == " ":
        result = result + "-" 
print(result)    
