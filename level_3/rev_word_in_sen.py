# Given a string, the task is to reverse the order of the words in the given string. (Without using any inbuilt function)

# Examples:

# Input: s = “hello everyone”

# Output: s = “everyone hello”

# Input: s = “i love programming very much”

# Output: s = “much very programming love i”

# For example:

# Test	Result
# rev_sentence_by_word("i love programming very much")
# much very programming love i


text = input()
result = ""
word = ""
for i in range(len(text)):
    if text[i] != " ":
        word = word + text[i]
    
    if text[i] == " ":
        result = " " + word + result
        word = ""
    elif i == len(text) - 1:
        result = word + result

print(result)



# a = "python is hard"
# b = ""
# ls = []

# for i in range(len(a)):
#     if a[i] != " ":
#         b = b + a[i]
#     else:
#         ls.append(b)
#         b = ""

# if b != "":
#     ls.append(b)

# empty = ""
# for i in range(len(ls) - 1, -1, -1):
#     empty = empty + ls[i] + " "

# print(empty)
      