from math import pi
from random import choice as ch

planets = [
  'Mercury',
  'Venus',
  'Earth',
  'Mars',
  'Saturn'
]

random_planet = ch(planets)
if random_planet == 'Mercury':
    surface_area = 4*pi*2440
elif random_planet == 'Venus':
    surface_area = 4*pi*6052
elif random_planet == 'Earth':
    surface_area = 4*pi*6371
elif random_planet == 'Mars':
    surface_area = 4*pi*3390
elif random_planet == 'Saturn':
    surface_area = 4*pi*58232
else:
    print("Oops! An error occured.")

print(f"Random Planet: {random_planet}")
print("It's surface area",round(surface_area,2))