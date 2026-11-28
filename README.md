# Python Bingo

## A Python Programming Teaching Aid

**Current Release: Beta 0.8**

Python Bingo is a terminal-based Bingo application developed as a teaching aid for students enrolled in introductory Python programming courses.

The project demonstrates fundamental programming concepts through a familiar, interactive game. Students can explore how functions, lists, dictionaries, loops, conditional statements, random number generation, exception handling, formatted output, and terminal control work together in a practical application.

Rather than presenting a finished application, Python Bingo is being developed and published incrementally. Each beta release introduces new functionality, improves existing code, or addresses limitations identified in earlier versions.

This approach allows students to observe the software development process, including debugging, testing, code organization, and iterative improvement.

## Educational Objectives

The project is intended to help introductory programming students:

- Understand how individual programming concepts work together in a complete application.
- Practice working with lists and dictionaries to organize and manipulate data.
- Explore functions and modular program design.
- Apply loops, conditional statements, and input validation.
- Understand random number generation and preventing duplicate selections.
- Explore file handling and data persistence.
- Use ANSI escape sequences to enhance terminal-based applications.
- Apply formatted string literals to create structured and aligned output.
- Understand the separation of program data, logic, and presentation.
- Recognize the importance of testing, debugging, and incremental software development.

## Development Philosophy

One of the central lessons of introductory programming is that a working application does not have to be complicated from the beginning.

Python Bingo began with basic number calling and Bingo card generation. Subsequent versions build on that foundation, introducing additional capabilities while providing opportunities to revisit and improve earlier code.

By preserving the beta releases, students can compare versions, identify changes, and see how a simple program evolves over time.

Not every feature is implemented immediately, and earlier versions may contain bugs, incomplete functionality, or opportunities for improvement. These are intentional opportunities to discuss the realities of software development.

## What's New in Beta 0.8?

Beta 0.8 focuses on improving the terminal interface and introducing the ability to mark called Bingo numbers.

New improvements include:

- ANSI escape sequences for colored terminal output.
- A screen-clearing function using ANSI escape sequences.
- Improved Bingo card formatting and column alignment.
- A new `marknumber()` function to track marked numbers.
- A reusable `formatcell()` function to manage individual cell formatting.
- Called numbers appearing in red when found on the player's card.
- The FREE center square automatically appearing in red.
- Prevention of duplicate entries in the marked-number list.
- Preservation of the original Bingo card values.
- Improved separation of program logic, data, and presentation.

These improvements demonstrate that terminal-based applications can provide interactive and visually engaging user interfaces without requiring a graphical user interface or third-party libraries.

## Current Features

### Number Caller

- Randomly selects from the standard set of 75 Bingo numbers.
- Displays the appropriate B, I, N, G, or O prefix.
- Prevents duplicate calls by removing selected numbers from the available pool.
- Maintains a session history of called numbers.
- Displays the called-number history when the caller ends the session.

### Bingo Card Generator

- Generates randomized 5 × 5 Bingo cards.
- Uses traditional Bingo column ranges.
- Prevents duplicate numbers within each column.
- Automatically assigns a FREE center square.
- Displays consistently formatted and aligned columns.

### Interactive Bingo Card

- Accepts letter-number combinations entered by the player.
- Determines whether called numbers appear on the player's card.
- Maintains a list of marked numbers.
- Displays marked numbers in red.
- Automatically displays the FREE space in red.
- Clears and redraws the Bingo card after each number is entered.
- Preserves the original numeric values for future winning-pattern detection.

### Game Type Selection

Players can select from four traditional Bingo game types:

1. Vertical
2. Horizontal
3. Diagonal
4. Full Card

Automatic detection of these winning patterns is planned for a future release.

## Requirements

- Python 3
- A terminal that supports ANSI escape sequences
- No third-party Python dependencies

The application uses Python's built-in `random` module.

For the best experience, run the application in a terminal such as:

- Windows Terminal
- macOS Terminal
- Linux Terminal
- Visual Studio Code integrated terminal

Some IDE output windows may not fully support ANSI colors or screen-clearing commands.

## Running the Program

Download the `bingo.py` file and save it in a folder on your computer.

Open a terminal, navigate to the folder, and run:

```bash
python bingo.py
```

On systems that use `python3` as the command, run:

```bash
python3 bingo.py
```

## How to Use

### Calling Numbers

Select option 1 from the main menu to call Bingo numbers.

Each call produces a letter-number combination, such as:

```text
B7
I23
N38
G55
O64
```

When prompted:

```text
Called Bingo (y/n)
```

Enter `n` to continue calling numbers or `y` to end the session and display the list of called numbers.

### Creating a Bingo Card

Select option 2 from the main menu.

Choose a game type, and the program will generate a randomized Bingo card using the following traditional number ranges:

| Column | Number Range |
|---|---|
| B | 1–15 |
| I | 16–30 |
| N | 31–45 |
| G | 46–60 |
| O | 61–75 |

The center square is automatically assigned FREE.

An example Bingo card might appear as follows:

```text
==============================
  B     I     N     G     O
==============================
  7     23    38    52    71
  12    19    33    48    64
  3     26   FREE   55    68
  15    17    42    60    73
  9     30    45    47    62
==============================
```

### Playing Bingo

When prompted, enter the number called using its corresponding letter and number.

```text
Enter the number called: B7
```

If the number appears on your Bingo card, it will be added to the marked-number list and displayed in red.

The card is automatically redrawn after each entry.

Previously marked numbers remain red, and entering the same number more than once will not create duplicate entries in the marked-number list.

Enter `BINGO` to end the current game.

Automatic verification of winning Bingo patterns is not yet implemented.

## Version History

### Beta 0.8

- Added ANSI escape sequences for colored text.
- Added the `clearscreen()` function using ANSI escape sequences.
- Improved Bingo card formatting and column alignment.
- Added the `marknumber()` function to track marked numbers.
- Added the `formatcell()` function to handle cell formatting.
- Called numbers found on the card are now displayed in red.
- FREE space is automatically displayed in red.
- Duplicate entries in `markednumbers` are prevented.
- Original Bingo card values are preserved.
- Improved separation of program logic and presentation.
- Removed file handling for now. 

### Beta 0.7

- Added error checking to `showmenu()` and `gametype()`.
- Introduced preliminary file-handling code for tracking called numbers.
- Added automatic Bingo card redrawing after a number is entered.
- Added the `checkbingo()` function to determine whether a called number appears on the card.

### Beta 0.6

- Moved Bingo card printing into its own function.
- Added a dictionary to organize Bingo game types.
- Added game type selection.
- Added the `main()` function to improve program organization.

### Beta 0.5

- Initial documented beta release.
- Implemented basic Bingo number-calling functionality.
- Implemented randomized Bingo card generation.
- Introduced the terminal-based menu interface.

## Python Concepts Demonstrated

| Concept | Application in Python Bingo |
|---|---|
| Variables | Storing numbers, choices, and game information |
| Constants | Defining ANSI color and reset sequences |
| Lists | Storing Bingo columns, called numbers, and marked numbers |
| Dictionaries | Organizing game types and Bingo columns |
| List comprehensions | Generating the pool of available Bingo numbers |
| Functions | Organizing the application into reusable components |
| Function parameters | Passing Bingo card data between functions |
| Return values | Returning generated cards and validation results |
| Loops | Generating, displaying, and processing game information |
| Conditional statements | Evaluating input and controlling program behavior |
| Exception handling | Handling invalid numeric input |
| Random number generation | Calling numbers and generating unique cards |
| Membership operators | Checking whether numbers exist in lists |
| String manipulation | Processing and normalizing player input |
| Formatted string literals | Creating aligned Bingo card columns |
| ANSI escape sequences | Displaying colored text and clearing the terminal |
| Boolean expressions | Determining whether cells should be marked |
| File handling | Introducing the foundation for future data persistence |
| Modular programming | Separating application responsibilities |
| Separation of concerns | Keeping program data independent of visual formatting |

## Separation of Data and Presentation

One of the most important improvements introduced in Beta 0.8 is the separation of the Bingo card's underlying data from its visual presentation.

Rather than replacing a called number with an X or embedding color information directly into the Bingo card lists, the application maintains a separate list of marked numbers.

For example:

```python
markednumbers = [7, 23, 55]
```

The `formatcell()` function determines how each number should be displayed:

```python
def formatcell(value, markednumbers):

    if value == "FREE" or value in markednumbers:
        return f"{RED}{value:^6}{RESET}"
    else:
        return f"{value:^6}"
```

This allows the program to change the appearance of a Bingo number without changing its original value.

This design will also simplify the implementation of automatic winning-pattern detection in future versions.

The same principle applies to many other areas of software development, including graphical user interfaces, web applications, databases, and mobile applications.

## Current Functions

| Function | Purpose |
|---|---|
| `main()` | Controls the overall application |
| `showmenu()` | Displays and validates the main menu |
| `gametype()` | Displays and validates game type selection |
| `get_bingo_numbers()` | Generates the pool of 75 Bingo numbers |
| `callnumber()` | Randomly calls Bingo numbers |
| `create_card()` | Generates a randomized Bingo card |
| `printcard()` | Displays the formatted Bingo card |
| `checkbingo()` | Determines whether a called number appears on the card |
| `marknumber()` | Adds matching numbers to the marked-number list |
| `formatcell()` | Formats individual Bingo card cells |
| `clearscreen()` | Clears the terminal using ANSI escape sequences |
| `openfile()` | Preliminary file-handling function requiring further development |

## Proposed Future Features

The following features are being considered for future beta releases:

- Automatic detection of vertical Bingo patterns.
- Automatic detection of horizontal Bingo patterns.
- Automatic detection of diagonal Bingo patterns.
- Automatic detection of full-card Bingo.
- Automatic verification when a player calls Bingo.
- Improved validation of all game inputs.
- Persistent storage of called numbers across sessions.
- Improved handling of status and error messages.
- Handling exhaustion of all 75 available numbers.
- Saving and loading Bingo cards.
- Supporting multiple Bingo cards.
- Enhanced terminal menus and visual effects.
- Animated number calling.
- Game statistics.
- Additional Bingo game types.

## Suggested Student Activities

Students are encouraged to download the source code, experiment with the application, and explore ways to improve it.

Possible activities include:

- Changing the color used to display marked numbers.
- Adding background colors to Bingo card cells.
- Using Unicode characters to create decorative card borders.
- Improving the terminal menu.
- Adding an animated number-calling sequence.
- Displaying the total number of marked cells.
- Creating a function to detect a winning Bingo pattern.
- Improving input validation.
- Implementing persistent game history.

Students are also encouraged to compare previous beta releases to identify how the application has evolved.

## Known Limitations

As an educational beta project, Python Bingo still contains several limitations:

- Winning Bingo patterns are not automatically detected.
- Game type selection does not yet affect winning conditions.
- Called numbers are not persistently saved between sessions.
- Preliminary file-handling functionality requires further development.
- Terminal colors and screen clearing may behave differently depending on the execution environment.
- Status messages may disappear when the card is redrawn.
- Caller mode does not yet gracefully handle exhaustion of all 75 available numbers.

These limitations provide opportunities for classroom discussion, debugging exercises, and future development.

## Project Status

**Beta 0.8 | Active Development | Educational Project**

Python Bingo is an ongoing educational software development project. New versions will continue to introduce programming concepts, improve existing functionality, and demonstrate practical software development techniques.

The goal is not simply to create a Bingo game. The goal is to demonstrate how a relatively simple idea can evolve into a more sophisticated application through incremental development.

## Author

Thomas MacMullen

Computer Science and Information Technology Educator

Developed as a teaching aid for introductory Python programming students.

---

**Learn Python. Write Code. Make Mistakes. Fix Bugs. Keep Building.**
