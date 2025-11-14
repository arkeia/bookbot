import sys
from stats import get_word_count
from stats import get_character_count
from stats import sort_character_count

def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()
    return ""


def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {get_word_count(text)} total words")
    print("-------- Character Count --------")
    char_count = get_character_count(text)
    char_count = sort_character_count(char_count)
    for i in range (len(char_count)):
        if char_count[i]['char'].isalpha():
            print(f"{char_count[i]['char']}: {char_count[i]['num']}")
    print("============== END =============")

main()
