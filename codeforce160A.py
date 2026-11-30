n=int(input())
l=list(map(int,input().split()))
l.sort(reverse=True)
 
s = sum(l)
c=0
ysum=0
for i in l:
    s=s-i
    ysum=ysum+i
    c=c+1
    if ysum>s:
        print(c)
        break
