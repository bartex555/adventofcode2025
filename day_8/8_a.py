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


for c in connections[:1000]:
    if c[2] in circuits[c[1]]: continue
    circuits[c[1]].extend(circuits[c[2]])
    new_circuit = circuits[c[1]]
    for a in new_circuit:
        circuits[a] = new_circuit

completed = []
for val in circuits.values():
    if val not in completed:
        completed.append(val)

lengths = list(map(lambda x : len(x),completed))

lengths.sort(reverse=True)
print(lengths[0] * lengths[1] * lengths[2])
