import numpy as np
from collections import deque

input = []
FLOOD_START = (98208,48870) #determined manually

with open('data.txt') as file:
    for line in file:
        line = line.split(',')
        input.append([int(line[0]),int(line[1])])



y_size,x_size = np.max(input,axis=0) + 5

compressed_grid = [[] for _ in range(y_size)]

def add_side(cord1,cord2):
    y1,x1 = cord1
    y2,x2 = cord2

    if y1 == y2:
        compressed_grid[y1].append((True,min(x1,x2),max(x1,x2)))
    elif x1 == x2:
        for i in range(min(y1,y2)+1,max(y1,y2)):
            compressed_grid[i].append((True,x1,x2))

add_side(input[0],input[-1])
for i in range(len(input)-1):
    add_side(input[i],input[i+1])

for slice in compressed_grid:
    slice.sort(key=lambda x: x[1])

def add_empty(slice):
    start = 0
    end = -1
    new = []
    for val in slice:
        end = val[1] - 1
        new.append((False,start,end))
        start = val[2] + 1
    new.append((False,start,int(x_size-1)))
    slice.extend(new)
    slice.sort(key=lambda x: x[1])

for slice in compressed_grid:
    add_empty(slice)


def find_slice_id(y,x):
    for i in range(len(compressed_grid[y])):
        test = compressed_grid[y][i][1]
        if x < compressed_grid[y][i][1]:
            return i - 1
    return len(compressed_grid[y]) -1

def find_next_cords(y,f,t):
    cords = []
    for range in compressed_grid[y]:
        if range[2] >= f and range[1] <= t:
            cords.append(range[1])
    return cords

def flood():
    queue = deque()
    queue.append((FLOOD_START[0],FLOOD_START[1]))
    while len(queue) > 0:
        y,x = queue.popleft()
        csi = find_slice_id(y,x)
        if (compressed_grid[y][csi][0]):
            continue

        compressed_grid[y][csi] = (True,compressed_grid[y][csi][1],compressed_grid[y][csi][2])
        for c in find_next_cords(y+1,compressed_grid[y][csi][1],compressed_grid[y][csi][2]):
            queue.append((y+1,c))
        for c in find_next_cords(y-1,compressed_grid[y][csi][1],compressed_grid[y][csi][2]):
            queue.append((y-1,c))

flood()


def splice_slice(slice):
    changed = True
    while changed:
        changed = False
        for i in range(len(slice)-1):
            if slice[i][0] == slice[i+1][0]:
                slice[i] = (slice[i][0],slice[i][1],slice[i+1][2])
                slice.pop(i+1)
                changed = True
                break

for slice in compressed_grid:
    splice_slice(slice)


areas = []
for i in range(len(input)):
    for j in range(i,len(input)):
        area = (abs(input[i][0] - input[j][0]) + 1) * (abs(input[i][1] - input[j][1]) + 1) 
        areas.append((area,i,j))

def check_valid_horizontal(y,f,t):
    for range in compressed_grid[y]:
        if range[1] <= f and range[2] >= t:
            return range[0]
    return False

def check_valid_vertical(x,f,t):
    for i in range(f,t+1):
        sid = find_slice_id(i,x)
        if not compressed_grid[i][sid][0]:
            return False
    return True

'''
#For debugging, of course the validity checks were completely wrong
#Now that the horizontal check is *finally* working it runs at least 100x faster
for i in range(15160,84150,1000):
    print(i, compressed_grid[i])

y1 = 15160
y2 = 84150
x1 = 82992
x2 = 15978
print(check_valid_horizontal(y1,min(x1,x2),max(x1,x2)))
print(check_valid_horizontal(y2,min(x1,x2),max(x1,x2)))
print(check_valid_vertical(x1,min(y1,y2),max(y1,y2)))
print(check_valid_vertical(x2,min(y1,y2),max(y1,y2)))
'''

areas.sort(reverse=True)

curr = 0
for area,i,j in areas:
    if curr % 100 == 0:
        print(curr)
    curr += 1
    y1,x1 = input[i]
    y2,x2 = input[j]

    if not check_valid_horizontal(y1,min(x1,x2),max(x1,x2)):
        continue
    if not check_valid_horizontal(y2,min(x1,x2),max(x1,x2)):
        continue
    if not check_valid_vertical(x1,min(y1,y2),max(y1,y2)):
        continue
    if not check_valid_vertical(x2,min(y1,y2),max(y1,y2)):
        continue

    print(area, i, j, y1, x1, y2,x2)
    break
