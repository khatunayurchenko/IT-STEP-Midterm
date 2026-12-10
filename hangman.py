# ==========================================
# IT STEP - Python Midterm Project
# Part 1 - Hangman Game
# ==========================================

# შემთხვევითი სიტყვის ასარჩევად შემოგვაქვს random მოდული
import random

# წინასწარ განსაზღვრული სიტყვების სია
words = [
    "python",
    "computer",
    "keyboard",
    "function",
    "variable",
    "developer",
    "programming",
    "library",
    "database",
    "algorithm"
]

# ფუნქცია სიიდან შემთხვევითი სიტყვის ასარჩევად
def choose_word() -> str:
    return random.choice(words)


# ფუნქცია ფარული სიტყვის საჩვენებლად
def display_word(word: str, guessed_letters: set) -> str:

    # ცარიელი სტრინგი შედეგის შესანახად
    result = ""

    # გადავუყვებით სიტყვის თითოეულ ასოს
    for letter in word:

        # თუ ასო გამოცნობილია, გამოვაჩენთ მას
        if letter in guessed_letters:
            result += letter + " "

        # წინააღმდეგ შემთხვევაში გამოვიტანთ ქვედა ტირეს
        else:
            result += "_ "

    return result.strip()


# ფუნქცია მომხმარებლისგან ასოს მისაღებად
def get_guess() -> str:

    while True:

        # მომხმარებელს ვთხოვთ ერთი ასოს შეყვანას
        guess = input("Enter a letter: ").strip().lower()

        # ვამოწმებთ, შეიყვანა თუ არა ერთი ინგლისური ასო
        if len(guess) == 1 and guess in "abcdefghijklmnopqrstuvwxyz":
            return guess

        else:
            print("Invalid input! Please enter one English letter.")


# თამაშის მთავარი ფუნქცია
def play_game() -> None:

    # შემთხვევითი სიტყვის არჩევა
    word = choose_word()

    # გამოცნობილი ასოების შესანახი ცარიელი Set
    guessed_letters = set()

    # დაშვებული არასწორი მცდელობების რაოდენობა
    attempts = 10

    print("\nWelcome to Hangman!")

    # თამაშის მთავარი ციკლი
    while attempts > 0:

        # ფარული სიტყვის ჩვენება
        print("\nWord:", display_word(word, guessed_letters))

        # დარჩენილი მცდელობების ჩვენება
        print(f"Attempts left: {attempts}")

        # მომხმარებლისგან ასოს მიღება
        guess = get_guess()

        # განმეორებით შეყვანილი ასოს შემოწმება
        if guess in guessed_letters:
            print("You have already entered this letter.")
            continue

        # ასოს დამატება Set-ში
        guessed_letters.add(guess)

        # ასოს შემოწმება
        if guess in word:
            print("Correct guess!")

        else:
            attempts -= 1
            print("Wrong guess!")

        # გამარჯვების შემოწმება
        if "_" not in display_word(word, guessed_letters):
            print(f"\nCongratulations! You won!")
            print(f"The word was: {word}")
            return

    # დამარცხების შემთხვევაში
    print("\nGame over! You lost.")
    print(f"The word was: {word}")


# მთავარი მენიუს ჩვენების ფუნქცია
def show_menu() -> None:

    print("\n" + "=" * 40)
    print("       IT STEP - HANGMAN GAME")
    print("=" * 40)
    print("1. Start New Game")
    print("0. Exit")


# პროგრამის მთავარი ფუნქცია
def main() -> None:

    # მენიუ განმეორდება პროგრამიდან გასვლამდე
    while True:

        show_menu()

        # მომხმარებლის არჩევანის მიღება
        choice = input("\nEnter your choice: ").strip()

        # ახალი თამაშის დაწყება
        if choice == "1":
            play_game()

        # პროგრამიდან გასვლა
        elif choice == "0":
            print("Thank you for playing!")
            break

        # არასწორი არჩევანის დამუშავება
        else:
            print("Invalid choice! Please try again.")


# პროგრამის გაშვება
if __name__ == "__main__":
    main()
