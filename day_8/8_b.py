from math import sqrt
input = []

with open('data.txt') as file:
    for line in file:
        line = line.split(',')
        input.append((int(line[0]),int(line[1]),int(line[2])))

connections = []

for i in range(len(input)):
    for j in range(i+1,len(input)):
        x_2 = pow(input[i][0] - input[j][0],2)
        y_2 = pow(input[i][1] - input[j][1],2)
        z_2 = pow(input[i][2] - input[j][2],2)
        connections.append((sqrt(x_2 + y_2 + z_2),i,j))


connections.sort()

circuits = dict((i,[i]) for i in range(len(input)))

last = 0

for c in connections:
    if c[2] in circuits[c[1]]: continue
    circuits[c[1]].extend(circuits[c[2]])
    new_circuit = circuits[c[1]]
    if len(new_circuit) == len(input):
        last = c
        break
    for a in new_circuit:
        circuits[a] = new_circuit

print(last)

print(input[last[1]])
print(input[last[2]])
print(input[last[1]][0] * input[last[2]][0])