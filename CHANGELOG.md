# Changelog

This document records the documented development milestones of Python Bingo. Version numbers identify educational beta iterations; earlier entries summarize the history previously recorded in the README and do not imply that Git tags or formal releases exist for every version.

## Version 1.0

### Changed
- Promote the RC1 application to Version 1.0 with updated version identifiers, version-specific regression assertions, and documentation.
- Retain all gameplay features, the MIT License, the single-file application architecture, and existing JSON formats.
- Retain 26 regression tests and the existing six-environment CI matrix.

### Release verification
- Stable publication is contingent on successful Version 1.0 verification. See GitHub Actions for actual test results.

## Version 1.0 RC1

### Added
- MIT License and README build-status and license badges.
- Six additional regression tests, bringing the suite to 26 tests.
- Coverage of version display, legacy caller records, duplicate calls and cards, partial settings and failed settings writes.

### Changed
- Application version identifier and logo now display Version 1.0 RC1.
- Documentation updated for the first stable release candidate.
- Gameplay and persisted JSON formats remain unchanged from Beta 0.13.

### Verification
- Local regression testing and user acceptance reported successful.
- RC1 continuous integration completed successfully on the existing six-environment matrix.
- Feature freeze remains in effect until Version 1.0.

## Beta 0.13

### Added
- Twenty standard-library unittest regression tests.
- Docstrings for key validation, persistence and gameplay functions.

### Fixed
- Final-ball claim handling and completion retry behavior.
- Completed history remains authoritative if active-save cleanup fails.
- Initial caller autosave errors remain visible.
- Boolean game types rejected by card verification.
- Main menu logo spacing.

### Changed
- JSON writes use unique temporary files, flush data before replacement and attempt cleanup on failure.
- Existing game and settings schemas remain unchanged.

### Known limitations
- Concurrent processes writing shared JSON data are not supported.
- Caller and player sessions remain independent.

## Beta 0.12

### Added
- Settings menu with persistent JSON preferences and restore-defaults option.
- Classic, High contrast, Blue and yellow, and Monochrome color themes.
- Color-only, combined color and symbol, and symbol-only marking.
- ASCII display mode and encoding-aware decorative character fallback.
- NO_COLOR environment variable support.
- Independent startup animation control, four picker speeds, and optional screen clearing.
- Default game type and card count preferences.
- Settings validation, temporary-file replacement, and fallback to defaults when configuration cannot be loaded.

### Changed
- Main menu adds Settings as option 7 while retaining Exit as option 6.
- Default marking combines colors and symbols; symbols remain available without color.
- Game selection and card count prompts accept configured defaults.

### Compatibility
- Existing Beta 0.11 game-save format is unchanged.
- Invalid settings files are preserved until preferences are successfully saved.
- Terminal contrast and character rendering depend on the environment.

## Beta 0.11

### Added
- One to four cards per player session, automatic marking across cards, and card cycling.
- Four Corners, X Pattern and Postage Stamp winning patterns.
- Coordinate-based pattern evaluation and deterministic SHA-256 card fingerprints.
- Caller-side verification using the submitted card and actual draw history.
- Saved-game deletion with confirmation, completed-session totals and CSV report export.
- Legacy single-card save migration.

### Changed
- Menu labels precede Unicode icons to maintain alignment.
- Player claims check all cards and display winning card IDs and columns.
- Caller and player results distinguish local claims from actual-call verification.

### Known limitations
- Card fingerprints do not establish prior registration; sessions are independent.
- Migrated saves may not be backward compatible with Beta 0.10.

## Beta 0.10

### Added
- Redesigned main menu, multicolored logo, Unicode icons, animated startup and About screen.
- JSON persistence for multiple caller and player sessions, automatic saving, manual saving and resuming games.
- Completed game history, unique game IDs and timestamps.
- Caller-side winning-pattern selection, dashboard display, pattern-specific confirmation and persistence.
- Save-file validation, temporary-file replacement and file error handling.

### Changed
- Caller and player controls now support saving and returning to the menu.
- Restored caller sessions reconstruct the remaining ball pool from called numbers.
- Older caller saves without a game type prompt for selection upon restoration.
- Startup and picker animations respect the ANIMATE setting.

### Known limitations
- Caller and player sessions remain independent; caller-side verification is manual.
- Concurrent writes to local save files are not supported safely.

## Beta 0.9

### Added
- Winning-pattern detection and claim validation for vertical, horizontal, diagonal, and full-card games.
- The ismarked() helper to treat the FREE cell as marked.
- Caller dashboard with latest ball, recent history, remaining-ball count, and full number board.
- Animated ball picker with progressively longer frame delays and an ANIMATE setting.
- Unicode feedback for winning patterns (🎉), confirmed wins (🏆), and invalid claims (🚫).
- Exit option and return-to-menu navigation.

### Changed
- Renamed the previous individual-number check to checknumber(); checkbingo() now validates winning patterns.
- Caller controls now use ENTER to draw, B to confirm a claim, and Q to quit.
- Called numbers appear in green on the caller board without asterisks.
- Input feedback persists across card and caller redraws.

### Fixed
- Invalid BINGO claims no longer end player sessions.
- Exhausting the ball pool ends the caller session without attempting another random draw.
- Duplicate marks remain prevented, and invalid ball identifiers are rejected.

### Deferred
- File persistence and automated verification against the caller's actual draw history.

## Beta 0.8

- Added ANSI colors and ANSI screen clearing.
- Improved card formatting and alignment.
- Introduced marknumber() and formatcell().
- Displayed marked numbers and FREE in red while preserving card values.
- Prevented duplicate marks and improved separation of logic and presentation.
- Deferred unfinished file handling.

## Beta 0.7

- Added error checking to showmenu() and gametype().
- Introduced preliminary file-handling code for called numbers.
- Added automatic card redraw after entry.
- Added the original checkbingo() function for individual-number lookup.

## Beta 0.6

- Moved card printing into its own function.
- Added a dictionary of game types and game selection.
- Introduced main() to improve organization.

## Beta 0.5

- Initial documented beta.
- Implemented basic number calling, randomized card generation, and a terminal menu.
