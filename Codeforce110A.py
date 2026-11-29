num=int(input())

count=0

while(num>0):
    n=num%10
    num=num//10
    if(n==4 or n==7):
        count=count+1
        
if count==4 or count==7:
    print("YES")
else:
    print("NO")
