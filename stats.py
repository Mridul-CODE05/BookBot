def count_words(booktext: str) -> int:
    a = booktext.split()
    count = 0
    for char in a:
        if char != " ":
            count += 1
    return count

def count_charc(booktext: str) -> dict[str, int]:
    count_dict = {}

    for charc in booktext.lower():
        if charc not in count_dict:
            count_dict[charc] = 1
        else:
            count_dict[charc] += 1
    return count_dict

def sort_on(counted_charc: tuple[str, int]) -> int:
    return counted_charc[1]

def chars_dict_to_sorted_list(booktest_dict: dict[str, int]) -> list[tuple[str, int]]:
    count_list: list[tuple[str, int]] = []
    
    for keys in booktest_dict:
        values = booktest_dict[keys]

        tuple = (keys, values)
        count_list.append(tuple)

        sorted_count_list = sorted(count_list, reverse=True, key=sort_on)

    return sorted_count_list


