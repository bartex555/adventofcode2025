

sum = 0
l = 0

with open('data.txt','r') as data:
    for line in data:
        l+= 1
        f = ('0',0)
        for i in range(len(line)-2):
            if ord(line[i]) > ord(f[0]):
                f = (line[i],i)
        
        s = ('0',0)
        for i in range(f[1]+1,len(line)):
            if ord(line[i]) > ord(s[0]):
                s = (line[i],i)
        
        print(f,s)
        sum += int(f[0]) * 10 + int(s[0])
        print(sum, l)

print(sum)