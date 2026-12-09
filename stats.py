
def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()


def word_counter(book_text):
    words = book_text.split()
    return len(words)


def character_counter(book_text):
    character_counts = {}
    book_text = book_text.lower()

    for character in book_text:
        if character in character_counts:
            character_counts[character] += 1
        else:
            character_counts[character] = 1

    return character_counts


def sort_on(item):
    return item[1]


def chars_dict_to_sorted_list(characters):
    characters_list = []

    for character in characters:
        count = characters[character]
        characters_list.append((character, count))

    return sorted(characters_list, key=sort_on, reverse=True)
