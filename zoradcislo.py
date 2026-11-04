print("Napiste cisla oddelene ciarov:")
user_input = input()

# Rozdelenie vstupu a prevod na zoznam čísel (int)
cisla = [int(x) for x in user_input.split(",")]

# Zistenie dĺžky zoznamu
n = len(cisla)

# Bublinkové triedenie
for i in range(n):
    for j in range(0, n - i - 1):
        if cisla[j] > cisla[j + 1]:
            # Výmena prvkov
            cisla[j], cisla[j + 1] = cisla[j + 1], cisla[j]

# Výpis zoradených čísel
print("Zoradené čísla:", cisla)
