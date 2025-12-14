import numpy as np

input = []

with open('data.txt') as file:
    for line in file:
        line = list(line)
        if line[-1] == '\n':
            line.pop()
        input.append(line)



beam = (0,input[0].index('S'))
saved_values = [[-1 for _ in range(len(input[i]))] for i in range(len(input))]

def trace(b):
    if saved_values[b[0]][b[1]] != -1:
        return saved_values[b[0]][b[1]]
    
    if b[0] == len(input) - 2:
        return 1

    if input[b[0]+1][b[1]] == '^':
        n1 = trace((b[0]+1,b[1]-1))
        n2 = trace((b[0]+1,b[1]+1))
        saved_values[b[0]][b[1]] = n1 + n2
        return n1 + n2
    else:
        n = trace((b[0]+1,b[1]))
        saved_values[b[0]][b[1]] = n
        return n


trace(beam)

print(trace(beam))