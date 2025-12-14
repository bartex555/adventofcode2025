from scipy.optimize import linprog
import numpy as np

all_lights = []
all_buttons = []
all_joltages = []

with open('data.txt') as file:
    for line in file:
        line = line.split(' ')
        light = list(line[0][1:-1])
        light = list(map(lambda x: x == '#',light))
        all_lights.append(light)

        button = []
        i = 1
        while line[i][0] == '(':
            b = line[i][1:-1]
            b = b.split(',')
            b = list(map(lambda x: int(x),b))
            button.append(b)
            i+=1
        all_buttons.append(button)

        joltage = line[i]

        if joltage[-1] == '\n':
            joltage = joltage[:-1]
        joltage = joltage[1:-1]
        joltage = joltage.split(',')
        joltage = list(map(lambda x: int(x),joltage))
        all_joltages.append(joltage)



test_b = [[3],[1,3],[2],[2,3],[0,2],[0,1]]
test_j = [3,5,4,7]

def find_combination(buttons,joltages):
    b_len = len(buttons)
    j_len = len(joltages)
    c = [1 for _ in range(b_len)]

    A_eq = np.zeros((j_len,b_len))
    for i in range(b_len):
        for v in buttons[i]:
            A_eq[v,i] = 1
    
    b_eq = np.array(joltages)

    res = linprog(c,A_eq=A_eq,b_eq=b_eq,integrality=1)
    return(int(np.round(res.fun)))


s = 0

for i in range(len(all_buttons)):
    val = find_combination(all_buttons[i],all_joltages[i])
    print(i,val)
    s += val

print(s)