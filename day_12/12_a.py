import numpy as np


PRESENT_AMOUNT = 6
presents = []

first_half = True

input = []

with open('data.txt') as file:
    shape = []
    for line in file:
        if first_half:
            if line == "\n":
                presents.append(np.array(shape,dtype=bool))
            elif line[0].isnumeric():
                shape = []
            else:
                line = [True if l == '#' else False for l in line[:-1]]
                shape.append(line)
            if len(presents) == PRESENT_AMOUNT:
                first_half = False
        else:
            dim, amounts = line.split(':')
            dim = [int(a) for a in dim.split('x')]
            amounts = [int(a) for a in amounts.split(' ')[1:]]
            input.append((tuple(dim),tuple(amounts)))

amounts = [int(np.sum(p)) for p in presents]

def count_trivial(size):
    return (size[0] // 3) * (size[1] // 3)


c_t = 0
c_im = 0
c_idk = 0
i = 0

for inp in input:
    print(i)
    i += 1
    present_count = sum(inp[1])
    trivial = count_trivial(inp[0])

    needed = sum([amounts[i] * inp[1][i] for i in range(len(amounts))])
    maximum = inp[0][0] * inp[0][1] 

    if (present_count <= trivial):
        print("Trivial")
        c_t += 1
    if (needed > maximum):
        print("Impossible")
        c_im += 1
    if (present_count > trivial and needed <= maximum):
        print("IDK :,(")
        c_idk += 1

print("Trivial:",c_t)
print("Impossible:",c_im)
print("Possible:",c_idk)
if c_idk <= 0:
    print("WHYYYYYY???")
    