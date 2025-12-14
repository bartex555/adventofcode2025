from copy import deepcopy
from math import log10, floor

input = []
operators = []

with open('data.txt') as file:
    for line in file:
        data = line.split(' ')
        data = filter(lambda x: x != '' and x != '\n',data)
        try:
            d = list(map(int,deepcopy(data)))
            input.append(d)
        except:
            operators = list(data)

length = [0 for _ in range(len(operators))]

for j in range(len(operators)):
    for i in range(len(input)):
        if floor(log10(input[i][j])) + 1 > length[j]:
            length[j] = floor(log10(input[i][j])) + 1

input_new = []

with open('data.txt') as file:
    i = 0
    for line in file:
        input_new.append([])
        n = 0
        for l in length:
            input_new[i].append(line[n:n+l])
            n += l + 1
        i += 1



s = 0

for j in range(len(operators)):
    print()
    add = operators[j] == '+'
    if add:
        n = 0
    else:
        n = 1
    for l in range(length[j]):
        curr = ''
        for i in range(len(input)):
            curr += input_new[i][j][l]
        
        if add:
            n += int(curr)
        else:
            n *= int(curr)
        print(curr, n)
    s += n

print(s)