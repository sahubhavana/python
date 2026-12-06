t=int(input())
for i in range(t):
    x=int(input())
    s=input()
    c=1
    maxi=1
    
    for i in range(1,x):
        if(s[i]==s[i-1]):
            c=c+1
        else:
            c=1
        
        maxi=max(maxi,c)

print(maxi+1)
