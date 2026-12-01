s = input()
l = list(s)

s1 = "HQ9"
found = False

for i in l:
    if i in s1:
        found = True
        break

if found:
    print("YES")
else:
    print("NO")
