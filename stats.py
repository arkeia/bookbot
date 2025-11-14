def get_word_count(text):
    words = text.split()
    return len(words)

def get_character_count(text):
    char_count = {}
    text = text.lower()
    for i in range(len(text)):
        if text[i] != ' ' and text[i] != '\n':
            char_count[text[i]] = char_count.get(text[i], 0) + 1
    return char_count

def sort_character_count(char_count):
    list = []
    for char in char_count:
        list.append({"char": char, "num": char_count[char]})
    list.sort(key=lambda x: x["num"], reverse=True)
    return list