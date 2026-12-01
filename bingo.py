############# Python Bingo ######################
# Beta Version .9
# Changes:
# 1. Added winning-pattern detection and validation
# 2. Redesigned the number caller interface
# 3. Added animated Bingo ball selection
# 4. Improved input feedback and game termination
#################################################

import random
import time
import sys

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"
ANIMATE = True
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
    print("Enter BINGO to claim a win or Q to quit.")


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


def showmenu():
    clearscreen()
    print("=================================")
    print("======= Welcome to Bingo! =======")
    print("1. Call numbers")
    print("2. Create card")
    print("3. Exit")
    while True:
        choice = input("Choose an option: ").strip()
        if choice in ("1", "2", "3"):
            return int(choice)
        print("Please enter 1, 2, or 3.")


def get_bingo_numbers():
    return [f"{letter}{number}" for index, letter in enumerate("BINGO")
            for number in range(index * 15 + 1, index * 15 + 16)]


def printcaller(callednumbers, remaining, message=""):
    clearscreen()
    print("=" * 60)
    print(f"{'PYTHON BINGO | CALLER STATION':^60}")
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


def callnumber():
    callednumbers = []
    bingonumbers = get_bingo_numbers()
    message = "Ready to draw the first ball."
    while bingonumbers:
        printcaller(callednumbers, len(bingonumbers), message)
        choice = input("ENTER: Draw | B: Bingo claimed | Q: Quit: ").strip().upper()
        if choice == "Q":
            break
        if choice == "B":
            # The caller does not have access to the player's card.
            answer = input("Has the winning card been verified? (y/n): ").strip().lower()
            if answer == "y":
                message = "BINGO! Game completed by caller."
                break
            message = "Claim not confirmed. Continue drawing."
            continue
        if choice != "":
            message = "Invalid option. Press ENTER, B, or Q."
            continue
        animate_picker(bingonumbers)
        number = random.choice(bingonumbers)
        bingonumbers.remove(number)
        callednumbers.append(number)
        message = f"Ball drawn: {number}"
    else:
        message = "All 75 balls have been called."
    if choice == "Q":
        message = "Caller session ended."
    printcaller(callednumbers, len(bingonumbers), message)
    input("Press ENTER to return to the main menu.")


def create_card():
    B = random.sample(range(1, 16), 5)
    I = random.sample(range(16, 31), 5)
    N = random.sample(range(31, 46), 5)
    G = random.sample(range(46, 61), 5)
    O = random.sample(range(61, 76), 5)
    N[2] = "FREE"
    return B, I, N, G, O


def playcard():
    markednumbers = []
    mygametype = gametype()
    B, I, N, G, O = create_card()
    bingocard = [B, I, N, G, O]
    message = "Your card is ready."
    while True:
        printcard(B, I, N, G, O, markednumbers, mygametype, message)
        numbercalled = input("Enter the number called: ").upper().strip()
        if numbercalled == "Q":
            break
        if numbercalled == "BINGO":
            if checkbingo(bingocard, markednumbers, mygametype):
                print(f"{GREEN}🏆 BINGO! Winning pattern confirmed! 🏆{RESET}")
                input("Press ENTER to return to the main menu.")
                break
            message = "🚫 Not a Bingo yet. Keep playing! 🚫"
            continue
        message = marknumber(B, I, N, G, O, numbercalled, markednumbers)
        if checkbingo(bingocard, markednumbers, mygametype):
            message += f"\n{GREEN}🎉 Winning pattern detected! Enter BINGO to claim it. 🎉{RESET}"


def main():
    while True:
        choice = showmenu()
        if choice == 1:
            callnumber()
        elif choice == 2:
            playcard()
        else:
            print("Thanks for playing Python Bingo!")
            break


if __name__ == "__main__":
    main()
