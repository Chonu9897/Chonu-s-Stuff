#Number guessing game

import random
score = 0

turn = []
tickle = random.randint(1, 100)


for i in range(0, 100):

    grant = int(input("Pick a number between 1 and 100 You have 10 tries to guess the actual number: "))
    if (grant > 100 or grant < 1):
        print("The value you chose was way too high please try again: ")
    else:
        turn.append(grant)
    if grant == tickle:
        score += 150
        print(f" You win, you guessed the number {tickle}\n Your Score was: {score}")
        break
    distance = abs(tickle - grant)
    if distance <= 1:
        score += 100
        print("Scalding HOT!!")
    elif distance <= 5:
        print("HOT!!!!!")
        score += 50
    elif distance <= 15:
        print("Warm")
        score += 25
    else:
        print("ICE COLD")
        score += 5
    if len(turn) == 10:
        print(f"The number was {tickle}, better luck next time!")
        print("Game Over!")
        break

    if grant < tickle:
        print("Hint: too low guess higher: ")
    else:
        print("Hint: too high guess lower: ")




print(f" Your Guesses: {turn}")
