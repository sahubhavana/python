n,m=map(int,input().split())
l=list(map(int,input().split()))
l.sort()
ans=float('inf')
for i in range(m-n+1):
    sum=l[i+n-1]-l[i]
    ans=min(ans,sum)
print(ans)
