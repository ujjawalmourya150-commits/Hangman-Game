import random
import hangman_art
from hangman_words import word_list

chosen_word = random.choice(word_list)
print(hangman_art.logo)
N = len(chosen_word)
print(chosen_word)
lives = 6
place_folder = ""
for position in range(N):
    place_folder += "_"
print(place_folder)

game_over = False
display = ""
correct_letter = []
while not game_over:
    guess = input("Enter a letter: ")
    display = ""
    for letter in chosen_word:
        if guess == letter:
            display += letter
            correct_letter.append(letter)
        elif letter in correct_letter:
            display += letter
        else:
            display += "_"
    print(display)
    if guess not in chosen_word:
        lives -= 1
        print(lives)
        if lives == 0:
            game_over = True
            print("Game Over")
            print(f"The correct word you are trying to guess is {chosen_word}")
    if "_" not in display:
        print("You Win")

    print(hangman_art.stages[lives])





