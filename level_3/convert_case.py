# 3. Convert uppercase characters to lowercase and lowercase characters to uppercase.

# Input: "PyThOn"

# Output: "pYtHoN"

text = input()
result = ""
for char in text:
    if 'A' <= char <= 'Z':
        result = result + chr(ord(char) + 32)
    elif 'a' <= char <= 'z':
        result = result + chr(ord(char) - 32)
    else:
        result = result + char
print(result)