def merge_alt(word1,word2):
    merged_words = ""
    max_length = max(len(word1),len(word2))
    for i in range(max_length):
        if i< len(word1):
            merged_words += word1[i]
        if i< len(word2):
            merged_words += word2[i]
    return merged_words
print(merge_alt("Interdependence","Mushroom"))
