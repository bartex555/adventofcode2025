from copy import deepcopy
decoder = { "out": 0 }
curr = 1

start = -1
dac = -1
fft = -1
graph = [[]]

with open('data.txt') as file:
    for line in file:
        if line[-1] == '\n':
            line = line[:-1]
        f, t = line.split(':')
        decoder[f] = curr
        if f == "svr":
            start = curr
        elif f == "dac":
            dac = curr
        elif f == "fft":
            fft = curr
        curr += 1
        graph.append(t.split(' ')[1:])


N = len(graph)
for i in range(N):
    graph[i] = [decoder[graph[i][j]] for j in range(len(graph[i]))]

paths = [(-1,-1,-1,-1) for _ in range(N)]
paths[0] = (1,0,0,0)

def dfs(n):
    if paths[n][0] != -1:
        return deepcopy(paths[n])

    sn,sd,sf,sb = 0,0,0,0
    for p in graph[n]:
        none, wdac, wfft, wboth = dfs(p)
        sn += none
        sd += wdac
        sf += wfft
        sb += wboth

    if n == dac:
        sd = sn
        sb = sf
    elif n == fft:
        sf = sn
        sb = sd
    paths[n] = (sn,sd,sf,sb)
    return sn,sd,sf,sb


print(dfs(start))