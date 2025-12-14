
decoder = { "out": 0 }
curr = 1

start = -1
graph = [[]]

with open('data.txt') as file:
    for line in file:
        if line[-1] == '\n':
            line = line[:-1]
        f, t = line.split(':')
        decoder[f] = curr
        if f == "you":
            start = curr
        curr += 1
        graph.append(t.split(' ')[1:])


N = len(graph)
for i in range(N):
    graph[i] = [decoder[graph[i][j]] for j in range(len(graph[i]))]

paths = [-1 for _ in range(N)]
paths[0] = 1

def dfs(n):
    if paths[n] != -1:
        return paths[n]

    sum = 0
    for p in graph[n]:
        sum += dfs(p)
    
    paths[n] = sum
    return sum


print(dfs(490))