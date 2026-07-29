# basic python quiz

question = ('how many continents are there?:',
            'which is the largest bird in the world?: ',
            'which is the most abundent gas in the atmosphere?: ',
            'which mammal lays eggs?:',
            'largest country in the world?: ')



options = (('A. 5', 'B. 6', 'C. 7', 'D. 8'),
            ('A. Eagle', 'B. Penguin', 'C. Ostrich', 'D. Flamingo'),
            ('A. Oxygen', 'B. Carbon Dioxide', 'C. Nitrogen', 'D. Argon'),
            ('A. Kangaroo', 'B. Hedgehog', 'C. Platypus', 'D. Echidna'),
            ('A. Canada', 'B. China', 'C. Russia', 'D. United States'))

answers =('C', 'C', 'C', 'C', 'C')

guesses =[]
score = 0
question_numb = 0

for question_numb, q in enumerate(question):
    print('-------------------------')
    print(q)
    for option in options[question_numb]:
        print(option)

    guess = input('enter (A,B,C,D):').upper()
    guesses.append(guess)
    if guess == answers[question_numb]:
        print('CORRECT!')
        score += 1
    else:
        print('INCORRECT!')
        print(f"{answers[question_numb]} is the correct answer")
    question_numb += 1
print('-------------------------')
print('      RESULTS            ')
print('+++++++++++++++++++++++++')

print('answers:', end='')
for guess in guesses:
    print(guess, end='')
print()

score = int(score / len(question) * 100)
print(f"Your score is: {score}%")