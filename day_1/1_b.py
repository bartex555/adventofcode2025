
LIMIT = 100

counter = 50

zeros = 0


def spin(line,counter):
    right = line[0] == "R"
    times = 0
    n = int(line[1:])
    while n >= LIMIT:
        times += 1
        n -= LIMIT
    if right:
        if counter + n > 100:
            times += 1
        res = (counter + n) % LIMIT 
    else: 
        if counter - n < 0 and counter != 0:
            times += 1
        res = (counter - n) % LIMIT
    if res == 0 and counter != 0:
        times += 1

    return times, res


with open('data.txt','r') as data:
    for line in data:
        times, counter = spin(line,counter)
        zeros += times

print(zeros)