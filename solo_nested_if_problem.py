'''# miniproject : Lesson 11 - Python Nested conditional IF
=========================================================================================
Program to calculate salary of employees Basic + DA

Write a program to be used to calculate salary of employees.
Salary consists of two components (1)Basic (2)DA an allowance
specified as some % of basic. Input to the program -> Basic
Rules and rates :
* Basic range minimum 1800 to maximum 10000 only allowed
* Basic less than 3600 the DA rate is 180% of basic
* Basic 3600 to less than 6000 DA rate 160% subject to
  minimum DA amount of 6480
* Basic 6000 and above DA rate is 140% subject to minimum
  DA amount of 9600
* salary = Basic + DA amount.
* Output -> basic, DA and salary
'''
import sys
basicmin = 1800
basicmax = 10000
basiclevel1 = 3600
basiclevel2 = 6000
DAlevel1 = 1.8
DAlevel2 = 1.6
DAlevel3 = 1.4
DAminlevel2 = 6480
DAminlevel3 = 9600

basic = float(input('Enter salary: '))

if basic >= basicmin and basic <= basicmax:
    if basic >= basicmin and basic < basiclevel1:
        DA = basic * DAlevel1
    elif basic >=basiclevel1 and basic < basiclevel2:
        DA = basic * DAlevel2
        if DA < DAminlevel2:
            da = DAminlevel2
    elif basic >= basiclevel2 and basic < basicmax:
        DA = basic * DAlevel3
        if DA < DAminlevel3:
            da = DAminlevel3
    salary = basic + DA
else:
    print('Basic pay out of acceptable range')
    sys.exit()
print('Basic:', basic)
print('DA:', DA)
print('Salary:', salary)


