def pause(n):
    for d in range(n):
        a = 1
        a+=2

t = 100 #amplitude
pl = 2 #frequency of symbols
smb = '@' #symbol
spacesmb = ' ' #space symbol
speed = 1900000 #speed

n = t//2
lst = [n]
while lst[-1] > 1:
    lst.append(n//pl)
    n-=lst[-1]
lst.reverse()
print(lst)
for i in range(len(lst)-2, 0, -1): lst.append(t - lst[i] + 1)
print(lst)
while 1:
    for i in lst:
        for j in range(i):
            print(end=spacesmb)
        print(smb)
        pause(speed)
    lst.reverse()