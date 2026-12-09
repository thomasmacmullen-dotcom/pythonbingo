############# Python Bingo ######################
# Beta Version .11
# Changes:
# 1. Redesigned main menu and animated startup
# 2. Added JSON save and resume for caller and player
# 3. Added completed game history and about screen
# 4. Added save-file validation and error handling
# 5. Added caller game type selection and persistence
# Beta .11: multiple cards, card IDs, verification, reports and saved-game management
#################################################

import random
import time
import sys
import json
import hashlib
import csv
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
VERSION = "0.11"
ANIMATE = True
DATA_DIR = Path.home() / ".pythonbingo"
SAVE_FILE = DATA_DIR / "saved_games.json"
HISTORY_FILE = DATA_DIR / "game_history.json"
GAME_TYPES = {1: "Vertical", 2: "Horizontal", 3: "Diagonal", 4: "Full Card", 5: "Four Corners", 6: "X Pattern", 7: "Postage Stamp"}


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


def winning_patterns(kind):
    # Coordinates are (column, row). Postage stamp means any 2x2 corner.
    if kind == 1:
        return [[(c, r) for r in range(5)] for c in range(5)]
    if kind == 2:
        return [[(c, r) for c in range(5)] for r in range(5)]
    diagonals = [[(i, i) for i in range(5)], [(i, 4-i) for i in range(5)]]
    if kind == 3:
        return diagonals
    if kind == 4:
        return [[(c, r) for c in range(5) for r in range(5)]]
    if kind == 5:
        return [[(0, 0), (0, 4), (4, 0), (4, 4)]]
    if kind == 6:
        return [diagonals[0] + diagonals[1]]
    if kind == 7:
        return [[(c+i, r+j) for i in range(2) for j in range(2)]
                for c in (0, 3) for r in (0, 3)]
    return []


def checkbingo(bingocard, markednumbers, mygametype):
    return any(all(ismarked(bingocard[c][r], markednumbers) for c, r in pattern)
               for pattern in winning_patterns(mygametype))


def card_id(card):
    # Stable readable fingerprint; not a cryptographic proof of prior registration.
    raw = json.dumps(card, separators=(",", ":"))
    code = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12].upper()
    return "-".join(code[i:i+4] for i in range(0, 12, 4))


def verify_card(card, calls, kind):
    validate_card(card, [])
    if kind not in GAME_TYPES or any(call not in get_bingo_numbers() for call in calls):
        raise ValueError("Invalid pattern or called number.")
    return checkbingo(card, {int(call[1:]) for call in calls}, kind)


def enter_claim(calls, kind):
    print("Enter the claimant's card ID and columns in printed top-to-bottom order.")
    claimed = input("Card ID (Q cancels): ").strip().upper()
    if claimed == "Q":
        return None
    card = []
    try:
        for letter in "BINGO":
            parts = input(f"{letter} column (five values, FREE in center): ").upper().split()
            card.append([x if x == "FREE" else int(x) for x in parts])
        validate_card(card, [])
        if card_id(card) != claimed:
            print("Card ID does not match the submitted card.")
            return None
        if not verify_card(card, calls, kind):
            print("No winning pattern using the actual calls.")
            return None
        return claimed
    except ValueError as error:
        print(f"Invalid card: {error}")
        return None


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
            choice = int(input("Enter your choice (1-7): "))
            if choice in GAME_TYPES:
                return choice
        except ValueError:
            pass
        print("Please enter a number between 1 and 7.")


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
    options = [
        "Call Bingo Numbers",
        "Create New Bingo Card",
        "Load Saved Game",
        "View Game History",
        "About Python Bingo",
        "Exit"
    ]
    icons = ["🎱", "🎟️", "📂", "📊", "ℹ️", "🚪"]
    for number, (icon, option) in enumerate(zip(icons, options), 1):
        print(f"    [{number}] {option:<25} {icon}")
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
            winner = enter_claim(callednumbers, mygametype)
            if winner:
                game["winning_card_id"] = winner
                if finish_game(game, "Bingo verified against caller history"):
                    message = f"🏆 BINGO! Verified card {winner}."
                    break
                message = "Could not record completion. Try again."
            else:
                message = "Claim not verified. Continue drawing."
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


def player_cards(game):
    # Legacy single-card saves are upgraded in memory.
    if "cards" not in game:
        game["cards"] = [{"card": game["card"], "markednumbers": game["markednumbers"]}]
        del game["card"]
        del game["markednumbers"]
    return game["cards"]


def playcard(game=None):
    if game is None:
        game = new_game("player")
        game["gametype"] = gametype()
        while True:
            count = input("How many cards (1-4)? ").strip()
            if count in ("1", "2", "3", "4"):
                break
        game["cards"] = []
        while len(game["cards"]) < int(count):
            card = list(create_card())
            if card_id(card) not in [card_id(item["card"]) for item in game["cards"]]:
                game["cards"].append({"card": card, "markednumbers": []})
    cards = player_cards(game)
    kind = game["gametype"]
    message = "Your cards are ready." + autosave(game)
    active = 0
    while True:
        item = cards[active]
        printcard(*item["card"], item["markednumbers"], kind, message)
        print(f"Card {active+1}/{len(cards)} | ID: {card_id(item['card'])}")
        print("N: Next card | X: Leave | Calls mark ALL cards")
        choice = input("Enter call or command: ").strip().upper()
        if choice == "N":
            active = (active + 1) % len(cards)
            message = "Card changed."
        elif choice == "Q":
            if save_game(game):
                return
            message = "Save failed. Try again or use X."
        elif choice == "X":
            if input("Leave without saving latest changes? (y/n): ").strip().lower() == "y":
                return
        elif choice == "S":
            message = "Game saved." if save_game(game) else "Save failed."
        elif choice == "BINGO":
            winners = [card_id(x["card"]) for x in cards if checkbingo(x["card"], x["markednumbers"], kind)]
            if winners:
                game["winning_card_ids"] = winners
                print(f"{GREEN}🏆 Local winning pattern: {', '.join(winners)}{RESET}")
                print("Show the caller the winning card and ID for actual-call verification.")
                for winner in cards:
                    if card_id(winner["card"]) in winners:
                        print("Card ID:", card_id(winner["card"]))
                        for letter, column in zip("BINGO", winner["card"]):
                            print(letter + ":", " ".join(map(str, column)))
                if finish_game(game, "Bingo confirmed locally by player"):
                    input("Press ENTER to return to menu.")
                    return
                message = "Could not record completion. Try again."
            else:
                message = "🚫 Not a Bingo yet."
        else:
            if choice not in get_bingo_numbers():
                message = "Invalid call. Enter a number such as B12."
                continue
            results = [marknumber(*x["card"], choice, x["markednumbers"]) for x in cards]
            message = " | ".join(f"{i+1}: {m}" for i, m in enumerate(results)) + autosave(game)
            winners = [str(i+1) for i, x in enumerate(cards) if checkbingo(x["card"], x["markednumbers"], kind)]
            if winners:
                message += f"\n{GREEN}🎉 Winning pattern on card(s) {', '.join(winners)}! Enter BINGO.{RESET}"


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
        if "cards" in game:
            cards = game["cards"]
            if not isinstance(cards, list) or not 1 <= len(cards) <= 4:
                raise ValueError("Invalid card collection.")
            for item in cards:
                if not isinstance(item, dict):
                    raise ValueError("Invalid card record.")
                validate_card(item.get("card"), item.get("markednumbers"))
            if len({card_id(item["card"]) for item in cards}) != len(cards):
                raise ValueError("Duplicate cards.")
        else:
            validate_card(card, game.get("markednumbers"))
    else:
        raise ValueError("Unknown game mode.")



def validate_card(card, marks):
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
    if not isinstance(marks, list) or any(type(x) is not int or x not in values for x in marks):
        raise ValueError("Invalid marked numbers.")
    if len(set(marks)) != len(marks):
        raise ValueError("Duplicate marks.")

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
                  else f"{GAME_TYPES[game['gametype']]} | {len(player_cards(game))} card(s)")
        print(f"{index}. {game['mode'].title()} | {detail} | {game.get('saved', game['started'])}")
    while True:
        choice = input("Choose a game, D to delete, or Q to return: ").strip().upper()
        if choice == "Q":
            return
        if choice == "D":
            number = input("Delete which saved game number? ").strip()
            if number.isascii() and number.isdecimal() and len(number) <= 9 and 1 <= int(number) <= len(games):
                target = games[int(number)-1]
                if input("Permanently delete this saved game? (y/n): ").strip().lower() == "y":
                    try:
                        write_records(SAVE_FILE, [g for g in read_records(SAVE_FILE) if g["id"] != target["id"]])
                    except (OSError, ValueError) as error:
                        input(f"Delete error: {error}. Press ENTER.")
                    return
            continue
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
        print(f"Completed sessions: {len(games)} | Caller: {sum(g['mode'] == 'caller' for g in games)} | Player: {sum(g['mode'] == 'player' for g in games)}")
        for game in reversed(games):
            print(f"{game.get('finished', '')} | {game['mode'].title()} | {game['result']}")
            if game["mode"] == "caller":
                print("Game type: " + GAME_TYPES.get(game.get("gametype"), "Not recorded"))
                print("Called: " + " ".join(game["callednumbers"]))
            else:
                print(f"{GAME_TYPES[game['gametype']]} | {len(player_cards(game))} card(s)")
    except (OSError, ValueError) as error:
        print(f"History error: {error}")
    if input("E: Export CSV | ENTER: Return: ").strip().upper() == "E":
        try:
            games = read_records(HISTORY_FILE)
            report = DATA_DIR / ("report-" + datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid4().hex[:8] + ".csv")
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            with open(report, "x", encoding="utf-8", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Mode", "Pattern", "Result", "Calls", "Cards", "Finished"])
                for game in games:
                    writer.writerow([game["mode"], GAME_TYPES.get(game.get("gametype"), "Unknown"), game["result"], len(game.get("callednumbers", [])), len(player_cards(game)) if game["mode"] == "player" else 0, game.get("finished", "")])
            print(f"Report saved: {report}.")
        except (OSError, ValueError) as error:
            print(f"Export error: {error}.")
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