# 1. Find the First and Last Occurrence
# Given a string and a character, find the first and last positions of that character.

# Input:
# text = "programming"
# ch = "m"

# Output:
# First occurrence: 6
# Last occurrence: 7

text = "programming"
k = input()
first = -1
last = -1
for i in range(len(text)):
    if text[i]==k:
        if first == -1:
            first = i
        last = i

print("first position:", first) 
print("last position:", last)       