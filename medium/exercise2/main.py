def count_words(text):
    text = text.lower()
    words = text.split()
    d={}
    for word in words:
        if word in d:
            d[word] += 1
        else:
            d[word] = 1
    return d
 
print(count_words("hello world hello"))  
print(count_words("AI is the future. The future is now."))      