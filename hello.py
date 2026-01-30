print("Hallo")
a: int = int(3)
b: int = int(5)


def summe(num1: int, num2: int) -> None:
    summe_a_b: int = int(a + b)
    print(f"A + B = {summe_a_b}")


if __name__ == "__main__":
    summe(a, b)

# 1. Standard: ends with newline
print("Step 1", "Done")

# 2. Custom end: stays on the same line for the next print
print("Loading", end="... ")
print("Complete!", end="\n")
print("Loading", end="... ")

# 3. Custom separator: changes space to something else
print("2026", "01", "30", sep="-")


# Lese einen Namen per input() ein und gib eine personalisierte Begrüßung aus (z.B. "Hallo [Name], schön dich kennenzulernen!")
question: str = str("What is your name? ")
name: str = str(input(question))
print(f"Hallo {name}, nice to meet you!")
