import random

easy_word= [ "cat","apple" ,"cherry","banana","mango"]
medium_word = ["python","planet","laptop","bottle"]
hard_word=["elephant","diamond","Television","microwave","computer"]

print("welcome to the password guessing game")
print("choose a difficulty level: easy, medium ,hard")

level = input("Enter the difficulty level: ").lower()
if level == "easy":
    secret = random.choice(easy_word)
elif level == "medium":
    secret = random.choice(medium_word)
elif level == "hard":
    secret = random.choice(hard_word)
else:
    print("Invalid choice.defaluting to easy level")
    secret = random.choice(easy_word)

attempts = 0
print ("\nGuess the  secret password!")
while True:
    guess= input("Enter your guess: ").lower()
    attempts += 1
    if guess == secret:
        print(f"Congratulations! You've guessed the password in {attempts} attempts.")
        break
    hint =""
    for  i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"

    print(f"Hint: {hint}")
    print(" game over ! Try again!\n")