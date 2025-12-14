import numpy as np

input = []

with open('data.txt') as file:
    for line in file:
        line = list(line)
        if line[-1] == '\n':
            line.pop()
        input.append(line)



beams_a = set([(0,input[0].index('S'))])
beams_b = set()

split = 0

i = 0
while (i < len(input) - 1):
    print(i)
    for b in beams_a:
        print(b)
        if input[b[0]][b[1]] == '.':
            input[b[0]][b[1]] = '|'
        elif input[b[0]][b[1]] == 'S':
            input[b[0]][b[1]] = 's'
        elif input[b[0]][b[1]] == '^':
            input[b[0]][b[1]] = '?'
        else:
            input[b[0]][b[1]] = '*'

        if input[b[0]+1][b[1]] == '^':
            split += 1
            if b[0] > 0:
                beams_b.add((b[0]+1,b[1]-1))
            if b[0] + 1 < len(input[0]):
                beams_b.add((b[0]+1,b[1]+1))
        else:
            beams_b.add((b[0]+1,b[1]))
    i += 1
    beams_a = beams_b
    beams_b = set()


for line in input:
    print(''.join(line))
print(split)