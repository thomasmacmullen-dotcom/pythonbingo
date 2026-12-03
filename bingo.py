############# Python Bingo ######################
# Beta Version .10
# Changes:
# 1. Redesigned main menu and animated startup
# 2. Added JSON save and resume for caller and player
# 3. Added completed game history and about screen
# 4. Added save-file validation and error handling
# 5. Added caller game type selection and persistence
#################################################

import random
import time
import sys
import json
from pathlib import Path
from datetime import datetime
from uuid import uuid4

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"
BLUE = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
BOLD = "\033[1m"
VERSION = "0.10"
ANIMATE = True
DATA_DIR = Path.home() / ".pythonbingo"
SAVE_FILE = DATA_DIR / "saved_games.json"
HISTORY_FILE = DATA_DIR / "game_history.json"
GAME_TYPES = {1: "Vertical", 2: "Horizontal", 3: "Diagonal", 4: "Full Card"}


def clearscreen():
    print("\033[2J\033[H", end="", flush=True)


def checknumber(B, I, N, G, O, numbercalled):
    columns = {"B": B, "I": I, "N": N, "G": G, "O": O}
    numbercalled = numbercalled.upper().strip()
    if len(numbercalled) < 2 or numbercalled[0] not in columns:
        return False
    try:
        number = int(numbercalled[1:])
    except ValueError:
        return False
    return number in columns[numbercalled[0]]


def marknumber(B, I, N, G, O, numbercalled, markednumbers):
    numbercalled = numbercalled.upper().strip()
    if numbercalled not in get_bingo_numbers():
        return "Invalid call. Enter a number such as B12 or G56."
    if checknumber(B, I, N, G, O, numbercalled):
        number = int(numbercalled[1:])
        if number in markednumbers:
            return f"{numbercalled} is already marked."
        markednumbers.append(number)
        return f"{numbercalled} found and marked!"
    return f"{numbercalled} is not on your card."


def ismarked(value, markednumbers):
    return value == "FREE" or value in markednumbers


def checkbingo(bingocard, markednumbers, mygametype):
    # The card is stored as five columns, not five rows.
    if mygametype == 1:
        for column in bingocard:
            if all(ismarked(value, markednumbers) for value in column):
                return True
    elif mygametype == 2:
        for row in range(5):
            if all(ismarked(bingocard[col][row], markednumbers) for col in range(5)):
                return True
    elif mygametype == 3:
        if all(ismarked(bingocard[i][i], markednumbers) for i in range(5)):
            return True
        if all(ismarked(bingocard[i][4-i], markednumbers) for i in range(5)):
            return True
    elif mygametype == 4:
        return all(ismarked(value, markednumbers) for column in bingocard for value in column)
    return False


def formatcell(value, markednumbers):
    if ismarked(value, markednumbers):
        return f"{RED}{value:^6}{RESET}"
    return f"{value:^6}"


def printcard(B, I, N, G, O, markednumbers, mygametype, message=""):
    clearscreen()
    print("=" * 30)
    print(f"{'PYTHON BINGO':^30}")
    print(f"{GAME_TYPES[mygametype]:^30}")
    print("=" * 30)
    print(f"{'B':^6}{'I':^6}{'N':^6}{'G':^6}{'O':^6}")
    print("=" * 30)
    for row in range(5):
        print(formatcell(B[row], markednumbers), formatcell(I[row], markednumbers),
              formatcell(N[row], markednumbers), formatcell(G[row], markednumbers),
              formatcell(O[row], markednumbers), sep="")
    print("=" * 30)
    print(f"Marked: {len(markednumbers)}/24 (plus FREE)")
    if message:
        print(message)
    print("BINGO: Claim | S: Save | Q: Save and return")


def gametype():
    print("Choose a Bingo Game Type:")
    for number, game in GAME_TYPES.items():
        print(f"{number}. {game}")
    while True:
        try:
            choice = int(input("Enter your choice (1-4): "))
            if choice in GAME_TYPES:
                return choice
        except ValueError:
            pass
        print("Please enter a number between 1 and 4.")


def logo(animate=False):
    print(f"{CYAN}{BOLD}{'P Y T H O N':^48}{RESET}")
    print(" " * 10, end="")
    for color, letter in zip([BLUE, RED, GREEN, YELLOW, MAGENTA], "BINGO"):
        print(f"{color}{BOLD}({letter}){RESET}  ", end="", flush=True)
        if animate and ANIMATE and sys.stdout.isatty():
            time.sleep(0.25)
    print(f"\n{('Beta Version ' + VERSION):^48}")


def startup():
    clearscreen()
    logo(True)
    if ANIMATE and sys.stdout.isatty():
        time.sleep(0.7)


def showmenu():
    clearscreen()
    print(f"{CYAN}╔{'═' * 46}╗{RESET}")
    logo()
    print(f"{CYAN}{'═' * 48}{RESET}")
    for option in ["🎱  [1] Call Bingo Numbers", "🎟  [2] Create New Bingo Card",
                   "📂  [3] Load Saved Game", "📊  [4] View Game History",
                   "ℹ   [5] About Python Bingo", "🚪  [6] Exit"]:
        print("    " + option)
    print(f"{CYAN}╚{'═' * 46}╝{RESET}")
    print(f"{YELLOW}Learn Python. Write Code. Keep Building.{RESET}")
    while True:
        choice = input("Choose an option (1-6): ").strip()
        if choice in ("1", "2", "3", "4", "5", "6"):
            return int(choice)
        print("Please enter a number between 1 and 6.")


def get_bingo_numbers():
    return [f"{letter}{number}" for index, letter in enumerate("BINGO")
            for number in range(index * 15 + 1, index * 15 + 16)]


def printcaller(callednumbers, remaining, mygametype, message=""):
    clearscreen()
    print("=" * 60)
    print(f"{'PYTHON BINGO | CALLER STATION':^60}")
    print(f"{CYAN}{('Game Type: ' + GAME_TYPES[mygametype]):^60}{RESET}")
    print("=" * 60)
    print(f"Balls called: {len(callednumbers):2}/75     Remaining: {remaining:2}")
    latest = callednumbers[-1] if callednumbers else "---"
    print("\n" + " " * 23 + "+-------------+")
    print(" " * 23 + "|  LAST BALL  |")
    print(" " * 23 + f"|{GREEN}{latest:^13}{RESET}|")
    print(" " * 23 + "+-------------+\n")
    print("Recent: " + ("  ".join(callednumbers[-8:]) or "No balls called"))
    print("\nCALLED NUMBER BOARD (green = called)")
    for index, letter in enumerate("BINGO"):
        cells = []
        for number in range(index * 15 + 1, index * 15 + 16):
            ball = f"{letter}{number}"
            cell = f"{number:2}"
            if ball in callednumbers:
                cell = f"{GREEN}{cell}{RESET}"
            cells.append(cell)
        print(f"{letter} | " + " ".join(cells))
    print("=" * 60)
    if message:
        print(message)


def animate_picker(bingonumbers):
    # Preview balls without removing any from the available pool.
    if not ANIMATE or not sys.stdout.isatty():
        return
    for frame in range(15):
        balls = random.sample(bingonumbers, min(5, len(bingonumbers)))
        display = " ".join(f"({ball:^3})" for ball in balls)
        print(f"\r{YELLOW}Mixing: {display:<30}{RESET}", end="", flush=True)
        # Gradually slow the animation as the picker settles.
        time.sleep(0.045 + frame * 0.012)
    print("\r" + " " * 55 + "\r", end="", flush=True)


def callnumber(game=None):
    if game is None:
        game = new_game("caller")
        game["callednumbers"] = []
    # Older Beta .10 saves may not have a game type yet.
    if "gametype" not in game:
        clearscreen()
        game["gametype"] = gametype()
    mygametype = game["gametype"]
    callednumbers = game["callednumbers"]
    # Reconstruct the available pool from saved calls, preventing duplicates.
    bingonumbers = [ball for ball in get_bingo_numbers() if ball not in callednumbers]
    message = "Ready to draw." if not callednumbers else "Caller game resumed."
    autosave(game)
    while bingonumbers:
        printcaller(callednumbers, len(bingonumbers), mygametype, message)
        choice = input("ENTER: Draw | B: Bingo | S: Save | Q: Menu: ").strip().upper()
        if choice == "Q":
            if save_game(game):
                return
            message = "Save failed. Try again or exit without saving (X)."
            continue
        if choice == "X":
            if input("Leave without saving latest changes? (y/n): ").lower().strip() == "y":
                return
            continue
        if choice == "S":
            message = "Game saved." if save_game(game) else "Save failed."
            continue
        if choice == "B":
            if input(f"Has the {GAME_TYPES[mygametype]} winning pattern been verified? (y/n): ").strip().lower() == "y":
                finish_game(game, "Bingo confirmed by caller")
                message = "🏆 BINGO! Game completed by caller."
                break
            message = "Claim not confirmed. Continue drawing."
            continue
        if choice != "":
            message = "Invalid option. Press ENTER, B, S, or Q."
            continue
        animate_picker(bingonumbers)
        number = random.choice(bingonumbers)
        bingonumbers.remove(number)
        callednumbers.append(number)
        message = f"Ball drawn: {number}" + autosave(game)
    else:
        finish_game(game, "All 75 balls called")
        message = "All 75 balls have been called."
    printcaller(callednumbers, len(bingonumbers), mygametype, message)
    input("Press ENTER to return to the main menu.")


def create_card():
    B = random.sample(range(1, 16), 5)
    I = random.sample(range(16, 31), 5)
    N = random.sample(range(31, 46), 5)
    G = random.sample(range(46, 61), 5)
    O = random.sample(range(61, 76), 5)
    N[2] = "FREE"
    return B, I, N, G, O


def playcard(game=None):
    if game is None:
        game = new_game("player")
        game["gametype"] = gametype()
        game["card"] = list(create_card())
        game["markednumbers"] = []
    markednumbers = game["markednumbers"]
    mygametype = game["gametype"]
    bingocard = game["card"]
    B, I, N, G, O = bingocard
    message = "Your card is ready." + autosave(game)
    while True:
        printcard(B, I, N, G, O, markednumbers, mygametype, message)
        numbercalled = input("Enter the number called: ").upper().strip()
        if numbercalled == "Q":
            if save_game(game):
                return
            message = "Save failed. Try again or enter X to leave without saving."
            continue
        if numbercalled == "X":
            if input("Leave without saving latest changes? (y/n): ").lower().strip() == "y":
                return
            continue
        if numbercalled == "S":
            message = "Game saved." if save_game(game) else "Save failed."
            continue
        if numbercalled == "BINGO":
            if checkbingo(bingocard, markednumbers, mygametype):
                print(f"{GREEN}🏆 BINGO! Winning pattern confirmed! 🏆{RESET}")
                finish_game(game, "Bingo confirmed by player")
                input("Press ENTER to return to the main menu.")
                return
            message = "🚫 Not a Bingo yet. Keep playing! 🚫"
            continue
        message = marknumber(B, I, N, G, O, numbercalled, markednumbers)
        message += autosave(game)
        if checkbingo(bingocard, markednumbers, mygametype):
            message += f"\n{GREEN}🎉 Winning pattern detected! Enter BINGO to claim it. 🎉{RESET}"


# ---------------- JSON persistence ----------------

def timestamp():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def new_game(mode):
    return {"id": uuid4().hex, "mode": mode, "started": timestamp()}


def read_records(path):
    # Missing files are normal on the first run. Damaged files are not overwritten.
    try:
        with open(path, "r", encoding="utf-8") as file:
            records = json.load(file)
    except FileNotFoundError:
        return []
    if not isinstance(records, list):
        raise ValueError("Expected a JSON list.")
    for record in records:
        validate_game(record)
        if path == HISTORY_FILE and not isinstance(record.get("result"), str):
            raise ValueError("Missing game result.")
    if len({record["id"] for record in records}) != len(records):
        raise ValueError("Duplicate game IDs.")
    return records


def write_records(path, records):
    # Write to a temporary file first so a failed write does not erase old data.
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    with open(temporary, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
    temporary.replace(path)


def validate_game(game):
    if not isinstance(game, dict):
        raise ValueError("Invalid game record.")
    if not all(isinstance(game.get(key), str) for key in ("id", "started")):
        raise ValueError("Missing game ID or start time.")
    if game.get("mode") == "caller":
        # Accept older saves without a pattern, but reject invalid supplied types.
        if "gametype" in game and (type(game["gametype"]) is not int or game["gametype"] not in GAME_TYPES):
            raise ValueError("Invalid caller game type.")
        calls = game.get("callednumbers")
        if not isinstance(calls, list) or any(not isinstance(x, str) or x not in get_bingo_numbers() for x in calls):
            raise ValueError("Invalid called numbers.")
        if len(set(calls)) != len(calls):
            raise ValueError("Duplicate called numbers.")
    elif game.get("mode") == "player":
        card = game.get("card")
        kind = game.get("gametype")
        if type(kind) is not int or kind not in GAME_TYPES:
            raise ValueError("Invalid game type.")
        if not isinstance(card, list) or len(card) != 5:
            raise ValueError("Invalid card.")
        values = []
        for col, column in enumerate(card):
            if not isinstance(column, list) or len(column) != 5:
                raise ValueError("Invalid column.")
            for row, value in enumerate(column):
                if col == 2 and row == 2:
                    if value != "FREE":
                        raise ValueError("Missing FREE square.")
                elif type(value) is not int or not col * 15 + 1 <= value <= col * 15 + 15:
                    raise ValueError("Invalid card number.")
                else:
                    values.append(value)
        if len(set(values)) != 24:
            raise ValueError("Duplicate card numbers.")
        marks = game.get("markednumbers")
        if not isinstance(marks, list) or any(type(x) is not int or x not in values for x in marks):
            raise ValueError("Invalid marked numbers.")
        if len(set(marks)) != len(marks):
            raise ValueError("Duplicate marks.")
    else:
        raise ValueError("Unknown game mode.")


def save_game(game):
    try:
        validate_game(game)
        records = read_records(SAVE_FILE)
        game["saved"] = timestamp()
        records = [record for record in records if record["id"] != game["id"]]
        records.append(game)
        write_records(SAVE_FILE, records)
        return True
    except (OSError, ValueError) as error:
        print(f"Save error: {error}")
        return False


def autosave(game):
    return "" if save_game(game) else "\n⚠ Save failed; progress is only in memory."


def finish_game(game, result):
    try:
        history = read_records(HISTORY_FILE)
        saves = read_records(SAVE_FILE)
        record = dict(game, result=result, finished=timestamp())
        history = [item for item in history if item["id"] != game["id"]]
        history.append(record)
        write_records(HISTORY_FILE, history)
        write_records(SAVE_FILE, [item for item in saves if item["id"] != game["id"]])
        return True
    except (OSError, ValueError) as error:
        input(f"Could not finish recording game: {error}\nPress ENTER to continue.")
        return False


def load_game():
    clearscreen()
    try:
        games = read_records(SAVE_FILE)
        completed = {item["id"] for item in read_records(HISTORY_FILE)}
        games = [game for game in games if game["id"] not in completed]
    except (OSError, ValueError) as error:
        input(f"Load error: {error}\nPress ENTER to return.")
        return
    if not games:
        input("No saved games. Press ENTER to return.")
        return
    print("📂 SAVED GAMES")
    for index, game in enumerate(games, 1):
        detail = (f"{GAME_TYPES.get(game.get('gametype'), 'Not selected')} | {len(game['callednumbers'])} calls" if game["mode"] == "caller"
                  else f"{GAME_TYPES[game['gametype']]} | {len(game['markednumbers'])}/24 marked")
        print(f"{index}. {game['mode'].title()} | {detail} | {game.get('saved', game['started'])}")
    while True:
        choice = input("Choose a game or Q to return: ").strip().upper()
        if choice == "Q":
            return
        if choice.isascii() and choice.isdecimal() and len(choice) <= 9 and 1 <= int(choice) <= len(games):
            game = games[int(choice) - 1]
            if game["mode"] == "caller":
                callnumber(game)
            else:
                playcard(game)
            return
        print("Invalid selection.")


def view_history():
    clearscreen()
    print("📊 GAME HISTORY")
    try:
        games = read_records(HISTORY_FILE)
        if not games:
            print("No completed games yet.")
        for game in reversed(games):
            print(f"{game.get('finished', '')} | {game['mode'].title()} | {game['result']}")
            if game["mode"] == "caller":
                print("Game type: " + GAME_TYPES.get(game.get("gametype"), "Not recorded"))
                print("Called: " + " ".join(game["callednumbers"]))
            else:
                print(f"{GAME_TYPES[game['gametype']]} | {len(game['markednumbers'])}/24 marked")
    except (OSError, ValueError) as error:
        print(f"History error: {error}")
    input("Press ENTER to return to the main menu.")


def about():
    clearscreen()
    logo()
    print("A Python programming teaching aid by Thomas MacMullen.")
    print("Learn Python. Write Code. Make Mistakes. Fix Bugs. Keep Building.")
    print("Caller and player games are independent.")
    print(f"Local data folder: {DATA_DIR}")
    print("https://github.com/thomasmacmullen-dotcom/pythonbingo")
    input("Press ENTER to return to the main menu.")


def main():
    startup()
    while True:
        choice = showmenu()
        if choice == 1:
            callnumber()
        elif choice == 2:
            playcard()
        elif choice == 3:
            load_game()
        elif choice == 4:
            view_history()
        elif choice == 5:
            about()
        else:
            print("Thanks for playing Python Bingo!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Last successful autosave is available from the menu.")