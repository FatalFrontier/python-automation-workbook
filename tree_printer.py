" docstring "
import random


print('Enter tree size:')
size = int(input('>'))

for row_num in range(1, size + 1):
#    print(' ' * (size - row_num) + '^' * (row_num * 2 - 1))
    leaves = ""
    for i in range(row_num * 2 - 1):
        if random.randint(1, 4) == 1:
            leaves += 'o'
        else:
            leaves += '^'
    print(' ' * (size - row_num) + leaves)

for i in range(2):
    print(' ' * (row_num - 1) + '#')
