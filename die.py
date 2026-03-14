"""
Author: Gnalen Mara
Purpose:this program simulates a die roll and prints the result to the user.
Date: 03/14/2026 

"""
import random
class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        return random.randint(1, self.sides)


# make a 6-sided die and roll it 10 times
six = Die()
print("6-sided die rolls:")
for _ in range(10):
    print(six.roll_die())

# make a 10-sided die and roll it 10 times
ten = Die(10)
print("\n10-sided die rolls:")
for _ in range(10):
    print(ten.roll_die())

# make a 20-sided die and roll it 10 times
twenty = Die(20)
print("\n20-sided die rolls:")
for _ in range(10):
    print(twenty.roll_die())
