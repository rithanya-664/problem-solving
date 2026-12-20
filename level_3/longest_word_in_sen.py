# Find the Longest Word in a Sentence
# Problem Statement:

# Given a sentence, find the longest word without using split() or max().

# If multiple words have the same maximum length, print the first one.
# Input	Expected Output
# """Python is powerful"""	powerful
# """I love coding"""	coding
# """cat dog elephant"""	elephant
# """apple mango grape"""	apple
# """Hi"""	Hi

a = "Python is powerful"
word = ""
longest_word = ""

for i in range(len(a)):
    if a[i] != " ":
        word = word + a[i]
    else:
        if len(word) > len(longest_word):
            longest_word = word
        word = ""  # Reset word after space

# Check the last word (since there is no space at the end)
if len(word) > len(longest_word):   # len("powerful") > len("Python") -> 8 > 6 (True!)
    longest_word = word             # longest_word = "powerful" nu update aagum


print(longest_word)
        