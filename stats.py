def get_word_count(file_contents: str) -> int:
    """
    Get word count of given string
    """
    
    wc: int = len(file_contents.split())
    return wc

def get_char_count(file_contents: str) -> dict:
    """Get a dictionary of character counts"""

    file_contents = file_contents.lower() # Convert to lower

    # Sum characters
    d: dict = {}
    for c in file_contents:
        d[c] = d.get(c, 0) + 1

    return d

def sort_on(char_tup):
    """Helper sort function"""
    return char_tup[1]

def chars_dict_to_sorted_list(char_dict: dict) -> list:
    """Return sorted list of character/count tuples"""

    # Convert dict to list of tuples
    lst: list = []
    for key, value in char_dict.items():
        lst.append(tuple([key, value]))

    # Sort
    sorted_lst: list = sorted(lst, reverse=True, key=sort_on)

    return sorted_lst