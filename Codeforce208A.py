s = input()
l = s.split("WUB")

ans = []

for i in l:
    if i != "":
        ans.append(i)

print(" ".join(ans))
