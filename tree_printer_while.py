# docstring
import random

print('Enter tree size:')
size = int(input('>'))

row_number = 1
while row_number <= size:
#    print(' ' * (size - row_number) + '^' * (row_number *  2 - 1))
    leaves = ""
    i = 1
    while i <= row_number * 2 - 1:
        if random.randint(1, 4) == 1:
            leaves += 'o'
        else:
            leaves += '^'
        i += 1
    print(' ' * (size - row_number) + leaves)
    row_number += 1

i = 0
while i < 2:
    print(' ' * (size - 1) + '#')
    i += 1
