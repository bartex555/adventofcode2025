

first_half = True

ranges = []
ids = []


with open('data.txt') as file:
    for line in file:
        if line == '\n':
            first_half = False
            continue
        if first_half:
            r = line.split('-')
            ranges.append((int(r[0]),int(r[1])))
        else:
            ids.append(int(line))

def in_range(r,a):
    return r[0] <= a <= r[1]

def fresh(ranges,a):
    for range in ranges:
        if in_range(range,a):
            return True
    return False

s = 0

for id in ids:
    if fresh(ranges,id):
        s += 1

print(s)