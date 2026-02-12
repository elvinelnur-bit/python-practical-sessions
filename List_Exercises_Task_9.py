text = "python is good python is easy"

count = 0

word_count = {}

splitted_text = text.split()

for word in splitted_text:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print(word_count)