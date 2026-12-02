n,b,d=map(int,input().split())
l=list(map(int,input().split()))

total=0
count=0

for i in l:
    if i<=b:
        total=total+i
         
         
        if total >d:
            count=count+1
            total=0

print(count)
