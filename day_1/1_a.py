
LIMIT = 100

counter = 50

zeros = 0


with open('data.txt','r') as data:
    for line in data:
        if line[0] == "R":
            counter = (counter + int(line[1:])) % LIMIT
        else: 
            counter = (counter - int(line[1:])) % LIMIT
        if counter == 0:
            zeros += 1

print(zeros)