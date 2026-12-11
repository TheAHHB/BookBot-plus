
<div align="center">

```text
 ____              _    ____        _
| __ )  ___   ___ | | _| __ )  ___ | |_
|  _ \ / _ \ / _ \| |/ /  _ \ / _ \| __|
| |_) | (_) | (_) |   <| |_) | (_) | |_
|____/ \___/ \___/|_|\_\____/ \___/ \__|

          BOOKBOT PLUS
       Simple Book & Text Analyzer
```

**A simple Python-based book and text analyzer.**

</div>

---

# BookBot Plus

A simple Python command-line application that analyzes text files and generates a report containing word counts and character frequencies.

## Features

- **Word Counting:** Counts the total number of words in a book.
- **Character Frequency Analysis:** Counts how many times each character appears.
- **Case-Insensitive Counting:** Treats uppercase and lowercase letters as the same character.
- **Frequency Sorting:** Sorts characters from most frequent to least frequent.
- **Command-Line Arguments:** Accepts a book's file path directly through the terminal.
- **Interactive Mode:** Prompts for a file path when no command-line argument is provided.
- **Default Book:** Uses `books/frankenstein.txt` when no path is provided and the input is left empty.
- **Formatted Reports:** Displays readable statistics, including formatted numbers and special character labels.

## Project Structure

```text
BookBot-plus/
├── books/
│   ├── frankenstein.txt
│   ├── mobydick.txt
│   └── prideandprejudice.txt
├── main.py
└── stats.py
```

## Requirements

- Python 3
- No external Python packages required.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/TheAHHB/BookBot-plus.git
```

Navigate to the project directory:

```bash
cd BookBot-plus
```

## Usage

### 1. Command-Line Mode

Pass the path to a text file as an argument:

```bash
python3 main.py books/frankenstein.txt
```

You can analyze other books by providing their paths:

```bash
python3 main.py books/mobydick.txt
```

```bash
python3 main.py books/prideandprejudice.txt
```

### 2. Interactive Mode

Run the program without arguments:

```bash
python3 main.py
```

The application will prompt you to enter a book path:

```text
========== BOOKBOT ==========
Analyze your book
=============================

Enter book path (books/frankenstein.txt):
```

Press Enter without entering a path to use the default book.

## Example Output

```text
========== BOOKBOT ==========
Analyze your book
=============================

Using book from argument: books/frankenstein.txt

========== REPORT ==========
Book: books/frankenstein.txt
Total words: 78,XXX

Character frequencies:
----------------------------
e            |   XX,XXX
t            |   XX,XXX
a            |   XX,XXX
[space]      |   XX,XXX
[newline]    |   XX,XXX
...
=============THEEND=============
```

*The numbers above are illustrative; actual results depend on the input file.*

## How It Works

The project is separated into two Python files:

### `main.py`

Handles the application's main workflow:

- Reads command-line arguments or requests a file path.
- Loads the selected book.
- Calls the analysis functions.
- Displays the final report.

### `stats.py`

Contains the core analysis functions:

| Function | Description |
|---|---|
| `get_book_text()` | Reads and returns the contents of a text file. |
| `word_counter()` | Counts the total number of words. |
| `character_counter()` | Counts the frequency of each character. |
| `sort_on()` | Provides the character count used for sorting. |
| `chars_dict_to_sorted_list()` | Converts character counts into a sorted list of tuples. |

## What I Learned

This project helped me practice fundamental Python concepts, including:

- Working with files and reading text.
- Functions and module imports.
- Dictionaries, lists, and tuples.
- Loops and conditional statements.
- Sorting with custom keys.
- Command-line arguments using `sys.argv`.
- Basic command-line application design.

## Acknowledgements

Built as a learning project while following the [Boot.dev](https://www.boot.dev/) Python curriculum.

### Supported Platforms
- macOS (Intel and Apple Silicon)(You may need to recompile the commend file)
- Windows
- Linux

---

**Author:** [TheAHHB](https://github.com/TheAHHB)

**Repository:** [BookBot-plus](https://github.com/TheAHHB/BookBot-plus)

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
