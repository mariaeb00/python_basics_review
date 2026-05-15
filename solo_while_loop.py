'''Lesson 12 - Python While Loop Problem statement
===================================================================================
Game : Guess the number between 1 to 20

User to input any number between 1 to 20 and
if the number is equal to the number generated
by computer then user wins. If he does not input
any number or consumes tries then he loses
and quits the program.'''

import sys, random
print('Welcome to Guess the number between 1 to 20')
tries = int(input('How many times would you like to guess?: '))

computer = random.randint(1,20)
guess = 0
cnt = 1

if tries > 0:
    while guess != computer and cnt <= tries:
        cnt += 1
        guess = int(input('Guess the number between 1 to 20: '))
        if guess < 0 or guess > 20:
            print('That number is out of range.')
        elif guess == 0:
            print('Bye!')
            sys.exit()
else:
    print('Need a positive number of tries')
if guess == computer:
    print('Winner, winner chicken dinner!')
else:
    print('You loose, but thanks for trying!')


