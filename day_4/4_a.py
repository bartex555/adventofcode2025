
grid = []

with open('data.txt','r') as data:
    for line in data:
        grid.append(list(line[:-1]))


def check(x,y,grid):
    if grid[y][x] == '.': return False
    n = 0
    for y_ in range(max(0,y-1),min(y+2,len(grid))):
        for x_ in range(max(0,x-1),min(x+2,len(grid[y_]))):
            if grid[y_][x_] == '@':
                n += 1
    if n <= 4:
        return True
    return False

new_grid = [['.' for _ in range(len(grid[i]))] for i in range(len(grid))]
s = 0

for y in range(len(grid)):
    for x in range(len(grid[y])):
        if check(x,y,grid):
            s += 1
            new_grid[y][x] = 'x'
        else:
            new_grid[y][x] = grid[y][x]

for line in new_grid:
    print(''.join(line))

print(s)