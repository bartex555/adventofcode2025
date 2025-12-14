from collections import deque
from math import inf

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
        


def to_bin_lights(l):
    lb = 0
    for i in range(len(l)):
        if l[-1-i]:
            lb += pow(2,i)
    return lb

def to_bin_button(b,length):
    bb = 0
    for i in b:
        bb += pow(2,length-i-1)
    return bb


def light_switch(l,b):
    return l ^ b

def find_best(lights,buttons):
    length = len(lights)
    lights = to_bin_lights(lights)
    buttons = [to_bin_button(b,length) for b in buttons]

    if lights == 0:
        return 0

    queue = deque()
    for b in buttons:
        l = light_switch(lights,b)
        queue.append((1,l))

    while len(queue) > 0:
        i, l = queue.popleft()

        if l == 0:
            return i
        
        for b in buttons:
            ln = light_switch(l,b)
            queue.append((i+1,ln))



s = 0

for i in range(len(all_lights)):
    best = find_best(all_lights[i],all_buttons[i])
    s += best
    print(i,best)

print(s)

