import random

print('Welcome to the number guessing game')
guessed_number = random.randint(1,100)
print(guessed_number)
lifes = 5

while True:
    user_guess = int(input('Please enter a number between 1 and 100: '))
    if user_guess == guessed_number:
        print('you win')
        break
    if user_guess > guessed_number:
        print('too high')
        lifes = lifes - 1
        print(f"{lifes} lifes is remaining")
    if user_guess < guessed_number:
        print('too low')
        lifes = lifes - 1
        print(f"{lifes} lifes is remaining")
    if lifes == 0:
        print('you have ran out of guesses')
        break