a, b = map(int, input().split())

odd = (a + 1) // 2

if b <= odd:
    print(2*b - 1)
else:
    print(2*(b - odd))
