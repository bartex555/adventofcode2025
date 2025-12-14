
grid = []

with open('data.txt','r') as data:
    for line in data:
        grid.append(list(line[:-1]))


def check(x,y,grid):
    if grid[y][x] == '.' or grid[y][x] == 'x': return False
    n = 0
    for y_ in range(max(0,y-1),min(y+2,len(grid))):
        for x_ in range(max(0,x-1),min(x+2,len(grid[y_]))):
            if grid[y_][x_] == '@':
                n += 1
    if n <= 4:
        return True
    return False

s = 0
change = True

while change:
    change = False
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if check(x,y,grid):
                change = True
                s += 1
                grid[y][x] = 'x'

    for line in grid:
        print(''.join(line))
    print(s)
    

print(s)