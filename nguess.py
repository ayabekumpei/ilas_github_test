import random

answer = random.randint(1, 100)
x = 0
y = 1

while x == 0:
    print('Attempt #',y,)
    guess = int(input('guess='))
    print('Your guess is', guess)
    y = y + 1

    if guess == answer :
        print('Good guess!')
        x = 1
    elif guess < answer:
        print('Too low')
    else:
        print('Too high')