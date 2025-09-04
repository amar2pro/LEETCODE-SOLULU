def merged(word1,word2):
    merged_words =" "
    max_letters = max(len(word1),len(word2))
    for letter in range(0,max_letters,2):
        if (letter ) < len(word1):
             merged_words += word1[letter: letter+2]
        if (letter ) < len(word2):
             merged_words += word2[letter:letter+2]
    return merged_words   

print(merged("Lynn","Sage"))

def rev(neno1):
    reversed = " "
    lengthneno = len(neno1)
    for i in range(lengthneno -1,-1,-1):
        if i < lengthneno :
            reversed += neno1[i]
    return reversed
print(rev("Lynn"))
