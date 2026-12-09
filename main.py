
import sys

from stats import (
    get_book_text,
    word_counter,
    character_counter,
    chars_dict_to_sorted_list
)


def main():
    print("========== BOOKBOT ==========")
    print("Analyze your book")
    print("=============================\n")

    if len(sys.argv) >= 2:
        file_path = sys.argv[1]
        print(f"Using book from argument: {file_path}")
    else:
        file_path = input("Enter book path (books/frankenstein.txt): ")
        if not file_path:
            file_path = "books/frankenstein.txt"

    book_text = get_book_text(file_path)

    total_words = word_counter(book_text)
    character_counts = character_counter(book_text)
    sorted_characters = chars_dict_to_sorted_list(character_counts)

    print("\n========== REPORT ==========")
    print(f"Book: {file_path}")
    print(f"Content: {book_text}")
    print(f"Total words: {total_words:,}")
    print("\nCharacter frequencies:")
    print("----------------------------")

    for character, count in sorted_characters:
        if character == " ":
            character = "[space]"
        elif character == "\n":
            character = "[newline]"
        elif character == "\t":
            character = "[tab]"

        print(f"{character:<12} | {count:>8,}")

    print("=============THEEND=============")


main()
