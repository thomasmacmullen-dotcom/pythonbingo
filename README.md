# Python Bingo

[![Python Bingo Tests](https://github.com/thomasmacmullen-dotcom/pythonbingo/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/thomasmacmullen-dotcom/pythonbingo/actions/workflows/tests.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## A Python Programming Teaching Aid

**Current Version: 1.0 | First stable version**

Python Bingo is a terminal-based application developed as a teaching aid for introductory Python programming students. The project demonstrates how familiar programming concepts combine into a complete application through incremental releases, debugging, and practical software development.

## Version 1.0

The first stable version brings together the complete feature set developed through the beta series and RC1. Gameplay, settings, and saved-game formats are unchanged from RC1. This promotion updates the application version and documentation without introducing new gameplay features. The 26-test regression suite and six-environment CI matrix remain in place. See the [Releases page](https://github.com/thomasmacmullen-dotcom/pythonbingo/releases) for published versions and [GitHub Actions](https://github.com/thomasmacmullen-dotcom/pythonbingo/actions) for verification results.

## Previous milestone: Version 1.0 RC1

The first release candidate retains Beta 0.13 gameplay and data formats. It adds the MIT License, final version identifiers, expanded regression coverage and release documentation. The candidate has passed local acceptance testing and the RC1 GitHub Actions workflow. No new gameplay features are introduced.

### Testing and compatibility

The 26 standard-library regression tests cover gameplay, persistence, accessibility settings, legacy records, duplicate rejection, version identification and recovery from settings-write failures. Continuous integration runs on Windows, Linux and macOS with Python 3.11 and 3.13. See [GitHub Actions](https://github.com/thomasmacmullen-dotcom/pythonbingo/actions) for current results.

## Previous milestone: Beta 0.13

- Final-ball claims: the caller can verify a claim after the 75th draw or press ENTER to finish.
- Retry completion if recording history fails.
- Recognize successful history recording even if active-save cleanup fails.
- Use unique temporary files, flush JSON data before replacement, and attempt cleanup after failures.
- Preserve initial autosave warnings on the caller dashboard.
- Reject Boolean game types in card verification.
- Improve logo spacing and add function docstrings.
- Include 20 automated regression tests in test_bingo.py.

### Running the tests

From the repository directory:

```bash
python -m unittest -v
```

The tests isolate storage in temporary directories, covering winning patterns, card validation, caller claims, final-ball handling, persistence, settings, legacy migration, multiple cards, and CSV export. All 26 RC1 tests passed locally; the same regression suite is retained for Version 1.0 with its version assertion updated. The existing game-save format is unchanged.

## Previous milestone: Beta 0.12

- Dedicated Settings menu (option 7); Exit remains option 6.
- Persistent preferences in settings.json in the existing .pythonbingo home directory.
- Four ANSI color themes: Classic, High contrast, Blue and yellow, and Monochrome.
- Three number-marking styles: Color only, Color + symbols, and Symbols only. The default is Color + symbols; symbols are automatically used when color is unavailable.
- Unicode or ASCII interface, with encoding-aware fallback for decorative characters.
- Support for the NO_COLOR environment variable to suppress ANSI colors.
- Independent startup animation toggle and ball-picker speeds: Off, Fast, Normal and Slow.
- Optional screen clearing.
- Configurable default game type and card count; press ENTER at the relevant selection prompt to accept the default.
- Restore default settings with confirmation.
- Validation of preferences, temporary-file replacement, and recovery to defaults when settings cannot be read.

Settings changes are applied after successful saving. A missing settings file uses built-in defaults; an invalid file is preserved until the user successfully saves preferences. The game-save schema is unchanged from Beta 0.11.

### Settings reference

| Preference | Default | Available choices |
|---|---|---|
| Color theme | Classic | Classic, High contrast, Blue and yellow, Monochrome |
| Display | Unicode | Unicode, ASCII |
| Startup animation | On | On, Off |
| Ball picker speed | Normal | Off, Fast, Normal, Slow |
| Number marking | Color + symbols | Color only, Color + symbols, Symbols only |
| Default game | Vertical | All seven winning patterns |
| Default cards | 1 | 1–4 |
| Clear screen | On | On, Off |

Select option 7 from the main menu, then select a numbered setting. Use Q to return. Option 9 restores defaults after confirmation. Actual contrast and Unicode rendering depend on the terminal and font; the high-contrast palette is not a guarantee of accessibility compliance.

## Previous milestone: Beta 0.11

- Play one to four cards simultaneously; each entered call marks all matching cards.
- Cycle cards with N; winning claims check every card.
- Seven winning patterns, including Four Corners, X Pattern and Postage Stamp (any 2 × 2 corner).
- Stable 12-hex-digit SHA-256-derived card fingerprints, formatted as three groups of four characters.
- Caller verifies submitted card columns and fingerprint against actual called numbers and the selected pattern.
- Delete unwanted saved sessions with D and confirmation.
- Completed-session totals and CSV history export with E.
- Corrected main menu alignment by placing icons after the labels.

**Before upgrading:** back up the .pythonbingo directory in your home folder. Older single-card records are supported, but migrated saves may not be readable by Beta 0.10.

## Previous milestone: Beta 0.10

- Redesigned six-option main menu with Unicode icons, colorful logo and animated startup.
- Automatic JSON saving for independent caller and player sessions.
- Multiple saved games, resume functionality, and completed game history.
- Caller selects a winning pattern before the first draw; the pattern appears on the dashboard, confirmation prompt, saved-game list and history.
- Unique game IDs and timestamps.
- Save-file validation, temporary-file replacement and file error handling.
- About screen and graceful interruption handling.

See [CHANGELOG.md](CHANGELOG.md) for the full development history.

## Requirements and Running

Python 3.7 or later is required (the code uses str.isascii()). Python 3.11 and 3.13 are included in continuous integration; older compatible versions are not independently verified by that matrix. A modern ANSI-compatible, UTF-8-capable terminal and a currently supported Python version are recommended. No third-party packages are needed.

```bash
git clone https://github.com/thomasmacmullen-dotcom/pythonbingo.git
cd pythonbingo
python bingo.py
```

Use `python3 bingo.py` if required on your system. Windows Terminal, macOS Terminal, Linux terminals and the VS Code integrated terminal are suitable. Emoji width and ANSI behavior vary by environment.

## Main Menu

| Option | Action |
|---|---|
| 1 | Call Bingo Numbers |
| 2 | Create New Bingo Card |
| 3 | Load Saved Game |
| 4 | View Game History |
| 5 | About Python Bingo |
| 6 | Exit |
| 7 | Settings |

The startup logo animates once on launch if enabled. Use Settings to control startup animation and picker speed independently. The source-level `ANIMATE = False` switch also disables both animations.

## Playing Bingo

### Caller Station

Choose the winning pattern before drawing. The dashboard displays the selected pattern, last ball, eight recent calls, called and remaining counts, and the full 75-number board. Called numbers use the selected marking style and theme. Choose Color only with the Classic theme to restore the green-only caller board. The animation previews available balls without removing them; only the final selection removes a ball.

| Command | Action |
|---|---|
| ENTER | Draw another ball |
| B | Enter the claimant's card ID and five columns to verify against actual calls |
| S | Save the current game |
| Q | Save and return to the menu |
| X | Leave without saving the latest changes after confirmation |

After all 75 balls have been called, press B to verify a final claim or ENTER to finish the session. The caller should announce the selected pattern to players.

### Player Station

Choose the same pattern as the caller and select one to four random 5 × 5 cards. Press N to cycle through cards. Each valid call is applied to all cards. The FREE center is automatically marked. Enter calls such as B7 or G55; matching numbers are marked using the selected theme and marking style. The application validates input and prevents duplicate marks.

| Column | Range |
|---|---|
| B | 1–15 |
| I | 16–30 |
| N | 31–45 |
| G | 46–60 |
| O | 61–75 |

| Command | Action |
|---|---|
| BINGO | Check all cards for a local winning pattern and display winning card IDs and columns |
| N | Display the next card |
| S | Save the current game |
| Q | Save and return to the menu |
| X | Leave without saving the latest changes after confirmation |

### Winning Patterns

| Type | Condition |
|---|---|
| Vertical | Any complete column |
| Horizontal | Any complete row |
| Diagonal | Either complete diagonal |
| Full Card | All 24 numbered squares marked |
| Four Corners | All four corner cells |
| X Pattern | Both diagonals |
| Postage Stamp | Any 2 × 2 corner block |

The FREE space counts as marked. 🎉 indicates a detected winning pattern, 🏆 a confirmed win, and 🚫 an invalid claim.

## Saving and Restoring Games

Progress is saved automatically when a session starts and during play. Manual saves are also available. The data directory is created in the user's home directory:

```text
.pythonbingo/
    settings.json
    saved_games.json
    game_history.json
```

Each game has a unique ID, mode, start timestamp and saved timestamp when successfully saved. Caller games store the selected game type and called numbers; player games store the selected game type and a list of cards, each with its own marked numbers. Older single-card saves are migrated in memory and saved in the new format when resumed. Completed games record their result and finish timestamp.

Choose Load Saved Game to resume an unfinished session. The caller reconstructs the available ball pool from previously called numbers, preventing repeated draws. Older caller saves without a game type prompt for a selection when resumed.

Game History displays completed-session totals, patterns and results. Press E to export a timestamped CSV report in the local data directory. The report includes Mode, Pattern, Result, Calls, Cards and Finished. In Load Saved Game, press D and select a session to permanently delete it after confirmation. JSON data is local to the user's computer. The program validates stored records and uses temporary files before replacing existing files. Invalid records cause an error rather than being silently overwritten.

Leaving with X does not delete existing autosaves. Interrupted sessions can be resumed from the last successful save.

## Educational Concepts

| Concept | Application |
|---|---|
| Lists, dictionaries and nested lists | Cards, game state and structured records |
| Functions and default parameters | Modular gameplay and resuming sessions |
| Loops and conditionals | Menus, input and game logic |
| Generator expressions and all() | Winning-pattern detection |
| random, enumerate() and zip() | Cards, ball selection and logo |
| ANSI escape sequences, Unicode and formatted strings | Terminal presentation |
| time.sleep(), carriage returns and flush=True | Animation |
| json.load() and json.dump() | Reading and writing game data |
| pathlib | Cross-platform data paths and file replacement |
| datetime | Timestamping sessions |
| uuid4() | Unique game IDs |
| Sets | Duplicate detection and completed-session filtering |
| Coordinate tuples, any() and all() | Data-driven winning patterns |
| hashlib and SHA-256 | Deterministic card fingerprints |
| csv | Exporting completed-session reports |
| Modulo | Cycling through cards |
| Configuration dictionaries and validation | Persistent preferences and defaults |
| Environment variables and encoding | NO_COLOR and Unicode fallback |
| Multipliers | Adjustable animation speed |
| Exception handling | Invalid input, file errors and interruption |
| unittest, mocking and fixtures | Regression testing and failure simulation |
| Continuous integration | Automated cross-platform verification |

### Separation of Data and Presentation

Cards are stored as five columns, with a separate list of marked numbers. The same helper determines whether cells count as marked for display and game rules:

```python
def ismarked(value, markednumbers):
    return value == "FREE" or value in markednumbers
```

Horizontal Bingo examines a fixed row across the five columns. Vertical and diagonal patterns use different indexing. This provides practical examples of two-dimensional data and Boolean logic.

### Function Reference

| Functions | Responsibility |
|---|---|
| main, showmenu, startup, logo, about | Navigation and presentation |
| gametype, get_bingo_numbers, create_card | Game setup |
| callnumber, printcaller, animate_picker | Caller gameplay and presentation |
| playcard, printcard, formatcell | Player gameplay and presentation |
| checknumber, marknumber, ismarked, winning_patterns, checkbingo | Validation and winning rules |
| card_id, verify_card, enter_claim | Fingerprints and actual-call verification |
| player_cards, validate_card | Multiple cards and legacy record migration |
| clearscreen | Terminal control |
| validate_settings, apply_settings, load_settings, save_settings | Preferences and theme management |
| symbol, show_symbols, paint_mark | Accessible presentation |
| choose_setting, settings_menu | Preferences interface |
| timestamp, new_game | Session metadata |
| read_records, write_records, validate_game | JSON storage and validation |
| save_game, autosave, finish_game | Session persistence and completion |
| load_game, view_history | Restoring sessions and viewing results |

## Suggested Student Activities

- Change ANSI colors or Unicode decorations.
- Experiment with the animation timing.
- Trace winning-pattern indexing and create test cases.
- Inspect the JSON files after saving and resuming a game.
- Explain how the caller reconstructs the remaining ball pool.
- Test missing or malformed save files using disposable test data.
- Add a new winning pattern or design an accessibility-friendly display.

## Known Limitations

- Caller and player sessions are independent; there is no network synchronization. Players must supply their winning card ID and five columns to the caller, in top-to-bottom order with FREE at the center.
- Player claims validate locally marked cells. Caller verification checks actual draw history, but a card fingerprint does not prove that the card was registered before the game started.
- Simultaneous processes writing the same data files are not supported safely.
- File errors can prevent saving or recording completion; users should heed error messages.
- ANSI colors and emoji rendering vary by terminal. Symbol marking and ASCII mode offer alternatives; color-only marking may still be difficult to distinguish.
- Automated regression tests are included; visual terminal compatibility requires manual testing.

## Development milestones

| Version | Focus |
|---|---|
| Beta 0.10 | Personality and persistence |
| Beta 0.11 | Cards, claims, corners, reports and saved-game management |
| Beta 0.12 | Style, settings and accessibility |
| Beta 0.13 | Testing, reliability and refinement |
| Version 1.0 RC1 | Final release candidate |
| Version 1.0 | First stable release |

Future maintenance releases may address defects or compatibility issues. New gameplay features are outside the Version 1.0 scope.

## Development Philosophy

A working application does not need to be complicated from the beginning. Python Bingo began with basic number calling and card generation; each beta builds upon that foundation. The goal is to teach how a simple idea evolves into a more sophisticated application through incremental development.

## License

Python Bingo is distributed under the [MIT License](LICENSE). Copyright (c) 2026 Thomas MacMullen. The license permits reuse, modification and redistribution subject to its conditions.

## Author

Thomas MacMullen

Computer Science and Information Technology Educator

Developed as a teaching aid for introductory Python programming students.

---

**Learn Python. Write Code. Make Mistakes. Fix Bugs. Keep Building.**
