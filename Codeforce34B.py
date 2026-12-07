n,m=map(int,input().split())

l=list(map(int,input().split()))
l.sort()
sum=0

for i in range(m):
    sum=sum+l[i]

print(abs(sum))
