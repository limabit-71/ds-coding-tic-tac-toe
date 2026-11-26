field=list(range(1, 10))
player=('X', 'O')

GEWINN_KOMBIS = (
    (1, 2, 3), (4, 5, 6), (7, 8, 9),   # Reihen
    (1, 4, 7), (2, 5, 8), (3, 6, 9),   # Spalten
    (1, 5, 9), (3, 5, 7),              # Diagonalen
)
switch = 0
def gewinner(field):
    for a, b, c in GEWINN_KOMBIS:
        if field[a - 1] == field[b - 1] == field[c - 1]:
            print("Gewinner")
            return field[a - 1]      # "X" oder "O"           
    return None
print(type(player))
def print_board(field):
    for i in range(0, 9, 3):
        print(field[i], field[i+1], field[i+2])
def input_Player():
    while True:
        eingabe = input(f"Spieler {player[switch]}, wähle ein Feld (1-9): ")
        if not eingabe.isdigit():
            print("Bitte eine Zahl eingeben.")
            continue
        index = int(eingabe) - 1
        if not 0 <= index <= 8:
            print("Nur Zahlen von 1 bis 9.")
            continue
        if field[index] in player:
            print("Das Feld ist schon belegt.")
            continue
        field[index] = player[switch]
        break
#Main 
while True:
    print_board(field)
    input_Player()
    print(field)
    gewinner(field)

    if switch == 0:
        switch = 1
    else:
        switch = 0
    
  


