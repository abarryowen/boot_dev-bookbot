import sys
from stats import get_word_count, get_char_count, chars_dict_to_sorted_list

def get_book_text(fpath: str) -> str:
    """Read file"""

    with open(fpath) as f:
        file_contents: str = f.read()

    return file_contents

def print_report(book_path: str, word_count: int, char_lst: list) -> None:
    """Print bookbot report"""

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")

    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")

    print("--------- Character Count -------")

    for t in char_lst:
        # Only print out alphabetic characters
        if t[0].isalpha():
            print(f"{t[0]}: {t[1]}")

    print("============= END ===============")

def main() -> None:

    if len(sys.argv) != 2:
        # Check filepath was provided
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    # Extract text from book
    fpath: str = sys.argv[1]
    file_contents: str = get_book_text(fpath) 

    # Get word count
    wc: int = get_word_count(file_contents)

    # Get character counts
    char_count: dict = get_char_count(file_contents)
    char_lst: list = chars_dict_to_sorted_list(char_count)

    # Print report
    print_report(fpath, wc, char_lst)


main()