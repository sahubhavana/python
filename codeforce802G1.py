s=input()
target = "heidi"
j=0

for i in range(len(s)):
  if j<len(target) and (s[i]==target[j]):
    j=j+1

if(j==len(target)):
  print("YES")
else:
  print("NO")
