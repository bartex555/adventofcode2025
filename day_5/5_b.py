
first_half = True

ranges = []

with open('data.txt') as file:
    for line in file:
        if line == '\n':
            break
        r = line.split('-')
        ranges.append((int(r[0]),int(r[1])))


ranges.sort()

curr_ranges = []

for r in ranges:
    i = -1
    for j in range(len(curr_ranges)):
        if curr_ranges[j][0] <= r[0] <= curr_ranges[j][1]:
            i = j
            break
    if i != -1:
        curr_ranges[j] = (curr_ranges[j][0],max(curr_ranges[j][1],r[1]))
    else:
        curr_ranges.append(r)

s = 0

for r in curr_ranges:
    s += r[1] - r[0] + 1

print(s)