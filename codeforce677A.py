n, h = map(int, input().split())

c = 0

l = list(map(int, input().split()))

for i in l:
    if i <= h:
        c += 1
    else:
        c += 2

print(c)
