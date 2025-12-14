
sum = 0
l = 0

with open('data.txt','r') as data:
    for line in data:
        l += 1
        n = ""
        start = 0
        for i in range(12,0,-1):
            curr = ('0',0)
            for j in range(start,len(line)-i):
                if ord(line[j]) > ord(curr[0]):
                    curr = (line[j],j)
            start = curr[1] + 1
            n += curr[0]
        print(n)
        sum += int(n)

        
        

print(sum)