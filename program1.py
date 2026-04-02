import re

UA_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
EN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def is_ukrainian(word):
    return bool(re.search(r'[а-яА-ЯіїєґІЇЄҐ]', word))

def custom_sort_key(word):
    word_lower = word.lower()
    result = []
    
    priority = 0 if is_ukrainian(word) else 1
    
    for char in word_lower:
        if char in UA_ALPHABET:
            result.append((priority, UA_ALPHABET.index(char)))
        elif char in EN_ALPHABET:
            result.append((priority, EN_ALPHABET.index(char)))
        else:
            result.append((priority, 1000, ord(char)))
    
    return result

def sort_words(words):
    return sorted(words, key=custom_sort_key)

def main():
    with open("text.txt", "r", encoding="utf-8") as f:
        text = f.read()
    
    print("Оригінальний текст:\n")
    print(text)
    
    words = re.findall(r'\w+', text)
    sorted_words = sort_words(words)
    
    print("\nВідсортований список:\n")
    print(sorted_words)

if __name__ == "__main__":
    main()