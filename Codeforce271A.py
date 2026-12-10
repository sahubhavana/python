n = int(input())
ans = False

while ans != True:
    n += 1
    s = str(n)

    if len(set(s)) == len(s):
        ans = True

print(n)
