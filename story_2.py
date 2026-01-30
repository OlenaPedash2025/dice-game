import random

# Variablendeklaration
# Lege drei Variablen an: name (Text), alter (Ganzzahl), kontostand (Kommazahl). Gib sie formatiert aus

name: str = "Olena"
alter: int = 46
kontostand: float = 0.0

# Formatted output using f-strings
print(f"Name: {name}")
print(f"Age: {alter}")
print(f"Account Balance: {kontostand:.2f} €")

# Einfacher Würfelwurf
# Importiere das random-Modul und lasse das Programm eine Zufallszahl zwischen 1 und 6 „würfeln“. Gib das Ergebnis aus#
dice: int = random.randint(1, 6)
print(f"Your number is {dice}")

# Benutzer vs. Zufall
# Schreibe ein Programm, das den Benutzer nach einer Zahl zwischen 1 und 6 fragt, dann eine Zufallszahl generiert und vergleicht, ob die Eingabe mit dem Wurf übereinstimmt
user_choice: int = int(input("Please, write your number from 1 to 6:\n"))
if dice == user_choice:
    print("You are lucky!")
else:
    print(f"You guessed wrong. The result was {dice}")

# Zwei Würfel simulieren
# Simuliere zwei Würfel: Generiere zwei Zufallszahlen, addiere sie und gib die Einzelwürfe sowie die Summe aus

total_sum: int = 0
rolls: list[int] = []

for _ in range(2):
    current_roll: int = random.randint(1, 6)
    rolls.append(current_roll)
    total_sum += current_roll

print(f"Rolls: {rolls[0]} and {rolls[1]}")
print(f"Total Sum: {total_sum}")


# Optional: Dynamische Würfelanzahl
# Lasse den Benutzer entscheiden, wie viele Würfel geworfen werden sollen (1–5). Generiere entsprechend viele Zufallszahlen und bilde die Gesamtsumme
user_input: int = int(
    input("How much time should I roll the die? (more then 3, please)\n")
)

for i in range(user_input):
    result: int = random.randint(1, 6)
    print((f"Roll {i + 1}: result {result}"))


# Optional: Würfelspeicher
# Speichere die letzten drei Würfe in separaten Variablen und gib sie in umgekehrter Reihenfolge aus

roll_last: int = 0
roll_prev: int = 0
roll_older: int = 0
history: list[int] = []
if user_input > 3:
    for i in range(user_input):
        current_roll = random.randint(1, 6)
        roll_older = roll_prev
        roll_prev = roll_last
        roll_last = current_roll

        # list
        history.append(current_roll)
        if len(history) > 3:
            history.pop(0)


reversed_history = history[::-1]


print(f"Last three (reversed): {reversed_history}")
print(f"{roll_last}, {roll_prev}, {roll_older}")
