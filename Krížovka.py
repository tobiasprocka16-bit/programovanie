doska = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

hraci = {"x": "hráč 1", "o": "hráč 2"}

vyherne_kombinacie = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
)

occupied = set()
print("|Vitajte v modernej krížovke|")

def display_doska():
    print()
    print(doska[0], "|", doska[1], "|", doska[2])
    print("--+---+--")
    print(doska[3], "|", doska[4], "|", doska[5])
    print("--+---+--")
    print(doska[6], "|", doska[7], "|", doska[8])
    print()

def kukni_symbol(symbol):
    for kombinacie in vyherne_kombinacie:
        if all(doska[pozícia] == symbol for pozícia in kombinacie):
            return True
    return False

def urob_move(symbol):
    while True:
        choise = input(f"{hraci[symbol]} ({symbol}), vyber poziciu (1-9): ")

        if not choise.isdigit():
            print("Prosím vyber číslo na doske.")
            continue

        pozícia = int(choise) - 1

        if pozícia < 0 or pozícia > 8:
            print("Prosím vyberte si jedno z čísel 1-9.")
            continue
        if pozícia in occupied:
            print("Toto číslo už bolo zadane.")
            continue

        doska[pozícia] = symbol
        occupied.add(pozícia)
        break

momentalny_hráč = "x"

while True:
    display_doska()

    urob_move(momentalny_hráč)

    if kukni_symbol(momentalny_hráč):
        display_doska()
        print(f"{hraci[momentalny_hráč]} vyhráva! |Výhra super!|")
        break

    if len(occupied) == 9:
        display_doska()
        print("|Remíza veľmi tesné!|")
        break


    momentalny_hráč = "o" if momentalny_hráč == "x" else "x"

print("|Ďakujem za vyskúšanie mojich piškvoriek|")

