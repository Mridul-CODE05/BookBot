import sys
from stats import count_words, count_charc, chars_dict_to_sorted_list

book_path = ""

if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
else:
     book_path = sys.argv[1]

def get_book_text(book_path: str) -> str:
    with open(book_path) as f:
        contents = f.read()
    return contents
    
def print_report(book_path: str, word_count: int, sorted_charc_count: list[tuple[str, int]]):
    
    print()
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")

    for c in sorted_charc_count:
        value = c[1]
        for i in c[0]:
            if i.isalpha():
                print(f"{i}: {value}")
    
    print("============= END ===============")



def main():
    contents = (get_book_text(book_path))
    counted_words = count_words(contents)
    charc_count = count_charc(contents)
    sorted_charc_count = chars_dict_to_sorted_list(charc_count)
    print_report(book_path, counted_words, sorted_charc_count)

main()