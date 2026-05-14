# Program for adding two numbers
# Created on May 14th, 2026 by Maria Branch

print('This program will add together two numbers')

try:
    x =input('Please type the first number:')
    y =input('Please type the second number:')
    x = int(x)
    y = int(y)
except:
    print('This function only accepts integer values')
else:

    z = x + y
    print('The sum of these numbers is', z)
# have to use , instead of + bc the + is used to concat strings, you cannot concat a int and a string 

## usage exec(open('C:/Users/649403/Desktop/python_projects/pythonaddition.py').read())
