import random

symbols = ['🍒', ' 🍇', '🍉', '7️⃣']


def play():
    results = random.choices(symbols, k=3)
    print(f"{results[0]} | {results[1]} | {results[2]}")
    if results[0] == results[1] == results[2] == '7️⃣':
        print("🎉 Jackpot! 🎉")
    else:
        print("Thanks for playing!")


while True:
    play()
    choice = input("Do you want to keep playing? Y or N : ")
    if choice.upper() == 'N':
        print("Goodbye! 👋")
        break
    elif choice.upper() != 'Y':
        print("Invalid choice. Exiting game.")
        break
