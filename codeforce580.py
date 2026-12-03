n = int(input())
l = list(map(int, input().split()))

count = 1
ans = 1

for i in range(1, n):
    if l[i] >= l[i-1]:
        count += 1
    else:
        count = 1

    ans = max(ans, count)

print(ans)
