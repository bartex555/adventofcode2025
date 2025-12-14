from copy import deepcopy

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

print(input)
print(operators)

s = 0

for j in range(len(operators)):
    add = operators[j] == '+'
    n = input[0][j]
    for i in range(1,len(input)):
        if add:
            n += input[i][j]
        else:
            n *= input[i][j]
    s += n
