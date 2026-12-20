a = "Hi every one in my room"
word = ""
even_words = ""

for i in range(len(a)):
    if a[i] != " ":
        word = word + a[i]
    else:
        if len(word) % 2 == 0:
            even_words = even_words + word + " " 
        word = ""

# Check the last word (since there is no space at the end)
if len(word) % 2 == 0:
    even_words = even_words + word

print(even_words)



#--------------------------------------------------------------------------------------------------

    
def print_even_length_strs(input_strs):
    word=""
    even_word=""
    for i in range(len(input_strs)):
        if input_strs[i]!=" ":
            word=word+input_strs[i]
        else:
            if len(word)>0 and len(word)%2==0:
                if even_word=="":
                    even_word= word
                else:    
                    even_word= even_word + "," + word 
            word=""
                
    if len(word)>0 and len(word)%2==0:
        if even_word=="":
            even_word=word
        else:    
            even_word = even_word + "," + word 
    print(even_word) 