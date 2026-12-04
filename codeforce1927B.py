
t = int(input())

for _ in range(t):
    n = int(input())
    s = input()

    ans = []

    i = 0
    while i < n:
        if i + 2 < n and (s[i+2] == 'a' or s[i+2] == 'e'):
            ans.append(s[i:i+2])
            i += 2
        else:
            ans.append(s[i:i+3])
            i += 3

    print(".".join(ans))
