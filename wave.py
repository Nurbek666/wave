def pause(n):
    for d in range(n):
        a = 1
        a+=2

i = 0
t = 20
step = 1
smb = '@'
speed = 1900000
while 1:
    if i == 0:
        stp = step
        while i < t:
            for j in range(i):
                print(' ', end='')
            print(smb)
            i+=stp
            if i % 2 == 0: 
                if i >= (t / 2): stp-=1
                else: stp+=1
            pause(speed)
        i = t
        continue
    if i == t:
        stp = step
        while i > 0:
            for j in range(i):
                print(' ', end='')
            print(smb)
            i-=stp
            if i % 2 == 0: 
                if i > (t / 2): stp+=1
                else: stp-=1
            pause(speed)
        i = 0