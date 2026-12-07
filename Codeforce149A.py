k=int(input())
 
l=list(map(int,input().split()))
l.sort()
 
sum=0
c=0
for i in range(len(l)-1,-1,-1):
    if sum>=k:
        break
    
    sum=sum+l[i]
    c=c+1
    i=i-1
    
if(sum>=k):
    print(c)
else:
    print(-1)
