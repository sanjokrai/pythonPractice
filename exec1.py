def count_vowels(text):
    match = {}
    for i in text.lower():
        if i in "aeiou":
            match[i] = match.get(i,0) + 1
    return match

print(count_vowels("Ethical Hacking"))
