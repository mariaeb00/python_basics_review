''' An agency provides parcel services to countries A and B and charges are
according to the weight of the parcel.
For country A: If the parcel weights <= 10kg, it is a $5 charge
               If the parcel weighs > 10 kg or <= 30 kg, it is a $10 charge
               And all parcels weight > 30kg are charges at $20
For country B: If the parcel weights <= 10kg, it is a $7 charge
               If the parcel weighs > 10 kg or <= 30 kg, it is a $12 charge
               And all parcels weight > 30kg are charges at $22
Determine the cost per package based on the users input of destination country and parcel weight'''

import sys

country = input('input country - A or B: ').upper() or '*'
weight = int(input('input parcel weight in kg: ') or 0)

if country in ['A', 'B'] and weight > 0:
    if country == 'A':
        if weight <=10:
            charge = '$5'
        elif weight <= 30:
            charge = '$10'
        else:
            charge = '$20'
    if country == 'B':
        if weight <=10:
            charge = '$7'
        elif weight <= 30:
            charge = '$12'
        else:
            charge = '$22'
else:
    print('We do not deliver to that country, or the weight you entered is not above 0kg')
    sys.exit()        
print(f'The total to deliver to {country} is {charge}')
