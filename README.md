# Python Bingo

## A Python Programming Teaching Aid

**Current Version: Beta 0.9 | Active Development | Educational Project**

Python Bingo is a terminal-based Bingo application developed as a teaching aid for introductory Python programming students. It demonstrates how fundamental programming concepts work together in a familiar, interactive application without requiring third-party libraries.

Rather than presenting a finished application, the project is developed incrementally. Each beta introduces functionality, improves existing code, or addresses limitations. Students can observe the software development process, including debugging, testing, code organization, and iterative improvement.

## What's New in Beta 0.9?

- Automatic winning-pattern detection for vertical, horizontal, diagonal, and full-card games.
- Validation of a player's BINGO claim against the selected winning pattern.
- Redesigned caller station with the latest ball, eight recent calls, counts of called and remaining balls, and a complete 75-number board.
- Green highlighting of called numbers, without asterisks.
- Animated ball picker that previews available balls and gradually slows before the actual draw.
- Persistent status and input feedback across screen redraws.
- Improved menu navigation, replay, and handling of all 75 balls being called.
- Unicode symbols for winning-pattern notifications, confirmed wins, and invalid claims.

See [CHANGELOG.md](CHANGELOG.md) for the development history.

## Educational Objectives

Students can use this project to:

- Practice functions, lists, dictionaries, loops, conditional statements, and exception handling.
- Generate random numbers and prevent duplicate selections.
- Work with nested lists and row, column, and diagonal indexing.
- Understand Boolean functions, generator expressions, and the built-in all() function.
- Create aligned terminal output using formatted strings, ANSI escape sequences, and Unicode.
- Explore animation using timing, carriage returns, and output buffering.
- Separate application data, logic, and presentation.
- Recognize the importance of testing, debugging, and incremental development.

## Requirements

- Python 3.6 or later (formatted string literals require Python 3.6 or newer).
- A terminal supporting ANSI colors and screen clearing, preferably with UTF-8 and emoji support.
- No third-party Python packages.

The program uses the standard-library modules `random`, `time`, and `sys`.

Windows Terminal, macOS Terminal, Linux terminals, and the Visual Studio Code integrated terminal are suitable environments. Some IDE output windows may not support every terminal feature.

## Running the Program

Clone or download the repository:

```bash
git clone https://github.com/thomasmacmullen-dotcom/pythonbingo.git
cd pythonbingo
python bingo.py
```

On systems where Python 3 is invoked using `python3`, run:

```bash
python3 bingo.py
```

## How to Play

The main menu provides three options:

```text
=================================
======= Welcome to Bingo! =======
1. Call numbers
2. Create card
3. Exit
```

### Caller Station

Select option 1 to start calling numbers. The caller dashboard displays the latest ball, the eight most recent calls, the number of balls called and remaining, and a board containing all 75 numbers. Previously called numbers appear in green.

```text
ENTER: Draw | B: Bingo claimed | Q: Quit:
```

| Control | Action |
|---|---|
| ENTER | Animate the picker and draw one available ball |
| B | Ask the caller to confirm whether a winning card has been verified |
| Q | End the caller session |

The animation displays temporary samples of available balls, without removing them. Only the final random selection is removed from the pool, preventing duplicate calls.

The session automatically ends when all 75 balls have been called. The caller can then return to the main menu.

### Player Station

Select option 2 and choose a game type. The program generates a randomized 5 × 5 Bingo card with a FREE center square.

| Column | Number range |
|---|---|
| B | 1–15 |
| I | 16–30 |
| N | 31–45 |
| G | 46–60 |
| O | 61–75 |

Example card:

```text
==============================
         PYTHON BINGO
           Vertical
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

Enter each called number, such as `B7` or `G55`. Matching numbers are marked in red, as is the FREE square. Input is normalized to uppercase, and the program reports invalid calls, numbers not on the card, and numbers already marked.

Enter `BINGO` to claim a win. The program validates the claim against the chosen game type. Enter `Q` to return to the main menu.

### Winning Patterns

| Game type | Winning condition |
|---|---|
| Vertical | Any complete column |
| Horizontal | Any complete row |
| Diagonal | Either complete diagonal |
| Full Card | All 24 numbered squares marked |

The FREE space automatically counts as marked for every pattern.

### Unicode Feedback

| Symbol | Meaning |
|---|---|
| 🎉 | Winning pattern detected; enter BINGO to claim it |
| 🏆 | Winning pattern confirmed |
| 🚫 | Invalid Bingo claim; continue playing |

## Python Concepts Demonstrated

| Concept | Application |
|---|---|
| Lists and nested lists | Bingo columns, cards, available balls, and marked numbers |
| Dictionaries | Game types and column lookup |
| Functions and parameters | Modular responsibilities and passing game state |
| Default parameters | Optional interface status messages |
| Loops and conditionals | Menus, card display, and game logic |
| Exception handling | Validating numeric menu and call input |
| List comprehensions and enumerate() | Generating the ball pool and displaying the board |
| Generator expressions and all() | Evaluating complete winning patterns |
| Random sampling and selection | Creating cards, animation previews, and ball draws |
| Formatted strings | Aligned cells and status messages |
| ANSI escape sequences | Colors and screen clearing |
| Unicode | Visual feedback symbols |
| time.sleep() | Animation timing |
| Carriage return and flush=True | In-place animation and immediate output |
| sys.stdout.isatty() | Skipping animation when output is not an interactive terminal |

## Design: Separation of Data and Presentation

The card is stored as five columns, rather than five rows. A separate list tracks marked numbers, preserving the original card values.

```python
bingocard = [B, I, N, G, O]
markednumbers = [7, 23, 55]
```

The helper function determines whether a cell counts as marked:

```python
def ismarked(value, markednumbers):
    return value == "FREE" or value in markednumbers
```

Both visual formatting and winning-pattern detection use this same rule. This illustrates how reusable logic can keep presentation and game rules consistent.

For example, horizontal Bingo is evaluated by looking at a fixed row across all five columns:

```python
for row in range(5):
    if all(ismarked(bingocard[col][row], markednumbers)
           for col in range(5)):
        return True
```

## Terminal Animation

The picker uses random samples, formatted strings, a carriage return, and progressively longer delays to simulate mixing balls.

```python
time.sleep(0.045 + frame * 0.012)
```

The animation is skipped when standard output is not an interactive terminal. To disable it manually, change the constant near the top of the source code:

```python
ANIMATE = False
```

## Function Reference

| Function | Responsibility |
|---|---|
| main() | Controls menu navigation and application lifecycle |
| showmenu() | Displays and validates the main menu |
| gametype() | Selects and validates a winning pattern |
| get_bingo_numbers() | Generates the 75 legal ball identifiers |
| callnumber() | Manages the caller session and draws balls |
| printcaller() | Displays the caller dashboard |
| animate_picker() | Previews available balls with terminal animation |
| create_card() | Generates five randomized columns and a FREE center |
| playcard() | Manages the player session and claims |
| printcard() | Displays the player card and status messages |
| checknumber() | Checks whether a called number is on the card |
| marknumber() | Validates calls and tracks matching numbers |
| ismarked() | Tests whether a cell counts as marked |
| checkbingo() | Evaluates the selected winning pattern |
| formatcell() | Formats individual cells and applies color |
| clearscreen() | Clears the terminal and resets the cursor position |

## Suggested Student Activities

- Change ANSI foreground or background colors and observe how alignment behaves.
- Replace ASCII borders with Unicode box-drawing characters.
- Experiment with the animation frame count and delay.
- Trace horizontal and diagonal indexing by hand.
- Create test cards that demonstrate valid and invalid winning patterns.
- Rewrite a generator expression using a conventional loop.
- Add another winning pattern, such as four corners.
- Design a file format for saving called numbers and player cards.

## Known Limitations

- Caller and player sessions are independent; there is no network connection or shared game state.
- The caller manually verifies a player's winning card. Player-side validation checks marked cells, not whether the caller actually drew those numbers.
- Cards and called-number histories are kept in memory and are not saved between sessions.
- Color-only marking may be difficult to distinguish for some users or in terminals without ANSI support.
- Unicode emoji display and character widths vary by terminal and font.
- Automated tests are not currently included in the repository.

## Proposed Development Roadmap

| Version | Proposed focus |
|---|---|
| Beta 0.9 | Winning patterns, caller interface, animation, and Unicode |
| Beta 0.10 | File handling and data persistence |
| Beta 0.11 | Saved games and game statistics |
| Beta 0.12 | Automated testing and final refinements |
| Version 1.0 | First stable release |

Future milestones are plans, not guarantees. Additional opportunities include multiple cards, improved accessibility, and shared caller/player game state.

## Development Philosophy

A working application does not have to be complicated from the beginning. Python Bingo began with basic number calling and card generation, and each version builds on that foundation.

The goal is not simply to create a Bingo game. It is to show how a relatively simple idea can evolve into a more sophisticated application through incremental development.

## Author

Thomas MacMullen

Computer Science and Information Technology Educator

Developed as a teaching aid for introductory Python programming students.

---

**Learn Python. Write Code. Make Mistakes. Fix Bugs. Keep Building.**
