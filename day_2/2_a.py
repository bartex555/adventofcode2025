

with open('data.txt') as data:
    for line in data:
        l = line[:-1] #avoid endline


l = l.split(',')

for i in range(len(l)):
    l[i] = l[i].split('-')

print(l)

s = 0

for r in l:
    for i in range(int(r[0]),int(r[1])+1):
        i_s = str(i)
        n = len(i_s)
        if (n % 2 != 0): continue #only check even length numbers

        a = i_s[:n // 2]
        b = i_s[n // 2:]

        if a == b:
            s += i
            print(i_s,a,b)

print(s)