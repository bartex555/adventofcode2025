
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
        correct = True

        for j in range(1,n//2+2):
            if n % j != 0: continue
            a = i_s[:j]

            times = 1
            this = True
            for k in range(j,n,j):
                if a != i_s[k:k+j]:
                    this = False
                    break
                else:
                    times += 1
            if this:
                correct = False
                break
        
        if correct or times <= 1:
            continue

        s += i
        print(i_s,times)

print(s)