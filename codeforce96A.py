s=input()
c0=1
c1=1
found=False
for i in range(len(s)-1):
    if s[i]=='0' and s[i+1]=='0':
        c0=c0+1
        c1=1
        if c0>=7:
            print("YES")
            found=True
            break
    elif s[i]=='1' and s[i+1]=='1':
        c1=c1+1
        c0=1
        if c1>=7:
            print("YES")
            found=True
            break
    else:
        c1=1
        c0=1

if not found:
    print("NO")
