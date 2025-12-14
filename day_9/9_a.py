from math import inf, copysign
from queue import Queue
import numpy as np

input = []

with open('data.txt') as file:
    for line in file:
        line = line.split(',')
        input.append((int(line[0]),int(line[1])))


areas = []

for i in range(len(input)):
    for j in range(i,len(input)):
        area = (abs(input[i][0] - input[j][0]) + 1) * (abs(input[i][1] - input[j][1]) + 1) 
        areas.append(area)

print(max(areas))