############# Python Bingo ######################
# Beta Version .8
# Changes:
# 1. Added ANSI escape sequences for colored text and clear screen
# 2. Added marknumber function to track marked numbers
# 3. Added formatcell function to handle cell formatting
# 4. Improved separation of program logic and presentation
#################################################


import random


RED = "\033[31m"
RESET = "\033[0m"

def clearscreen():
    print("\033[2J\033[H", end="", flush=True)

def marknumber(B, I, N, G, O, numbercalled, markednumbers):

    numbercalled = numbercalled.upper().strip()

    if checkbingo(B, I, N, G, O, numbercalled):
        number = int(numbercalled[1:])

        if number not in markednumbers:
            markednumbers.append(number)

def formatcell(value, markednumbers):

    if value == "FREE" or value in markednumbers:
        return f"{RED}{value:^6}{RESET}"
    else:
        return f"{value:^6}"

def checkbingo(B, I, N, G, O, numbercalled):

    numbercalled = numbercalled.upper().strip()

    columns = {
        "B": B,
        "I": I,
        "N": N,
        "G": G,
        "O": O
    }

    if len(numbercalled) < 2:
        print("Invalid number!")
        return False

    letter = numbercalled[0]

    try:
        number = int(numbercalled[1:])
    except ValueError:
        print("Invalid number!")
        return False

    if letter not in columns:
        print("Invalid Bingo letter!")
        return False

    if number in columns[letter]:
        print("Number found!")
        return True
    else:
        print("Number not found!")
        return False


def openfile():
        with open('callednumbers.txt', 'w') as file:
            return file

def printcard(B, I, N, G, O, markednumbers):

    clearscreen()

    print("=" * 30)
    print(f"{'B':^6}{'I':^6}{'N':^6}{'G':^6}{'O':^6}")
    print("=" * 30)

    for row in range(5):
        print(formatcell(B[row], markednumbers),
              formatcell(I[row], markednumbers),
              formatcell(N[row], markednumbers),
              formatcell(G[row], markednumbers),
              formatcell(O[row], markednumbers),
              sep="")

    print("=" * 30)

def gametype():
    gametype = {
        "Vertical": 1,
        "Horizontal": 2,
        "Diagonal": 3,
        "Full Card": 4
    }

    print("Choose a Bingo Game Type:")

    for game, number in gametype.items():
        print(f"{number}. {game}")

    # Get the user's choice
    while True:
        while True:
            try:
                choice = int(input("Enter your choice (1-4): "))
                break
            except ValueError:
                print("Please enter a number.")

        # Find the selected game
        for game, number in gametype.items():
            if choice == number:
                print(f"You selected {game}")
                return choice
        else:
            print("Invalid selection!")


def showmenu():
    clearscreen()
    print("=================================")
    print("======= Welcome to Bingo! =======")
    print("Choose 1 to call numbers")
    print("Choose 2 to create card")
    while True:
        try:
            mychoice = int(input("Choose your choice: "))
            if mychoice < 1 or mychoice > 2:
                print("Please enter a number between 1 and 2.")
            else:
                return mychoice
        except ValueError:
            print("Please enter a number between 1 and 2.")



def get_bingo_numbers():
    bingonumbers = [f"B{n}" for n in range(1, 16)] + \
                   [f"I{n}" for n in range(16, 31)] + \
                   [f"N{n}" for n in range(31, 46)] + \
                   [f"G{n}" for n in range(46, 61)] + \
                   [f"O{n}" for n in range(61, 76)]
    return bingonumbers


def callnumber():
    callednumbers = []
    bingonumbers = get_bingo_numbers()
    while True:
        number = random.choice(bingonumbers)
        callednumbers.append(number)
        print(number)
        bingonumbers.remove(number)
        bingodone = input("Called Bingo (y/n)").lower()
        if bingodone == 'y':
            print(callednumbers)
            break


def create_card():
    # Generate five columns of random numbers
    B = random.sample(range(1, 16), 5)
    I = random.sample(range(16, 31), 5)
    N = random.sample(range(31, 46), 5)
    G = random.sample(range(46, 61), 5)
    O = random.sample(range(61, 76), 5)

    # The center square is always FREE
    # We overwrite N[2] which was actually assigned a number
    # Possibly correct that behavior if needed
    N[2] = "FREE"
    return B, I, N, G, O

def main():

    if showmenu() == 1:
        callnumber()

    else:
        markednumbers = []

        mygametype = gametype()
        B, I, N, G, O = create_card()

        bingocard = [B, I, N, G, O]

        printcard(B, I, N, G, O, markednumbers)

        while True:

            numbercalled = input("Enter the number called: ")
            numbercalled = numbercalled.upper().strip()

            if numbercalled == "BINGO":
                break

            marknumber(B, I, N, G, O,
                       numbercalled, markednumbers)

            printcard(B, I, N, G, O, markednumbers)

if __name__ == "__main__":
    main()