

word = {}

text = input("input")


def count_words(text):
    count = 0;
    for _ in text.split():
        count = count + 1  
    return count;
    
def unique_words(text):
    seen = []
    for i in text.lower().split():
        if i not in seen :
            seen.append(i)

    return len(seen)


print(unique_words(text))


