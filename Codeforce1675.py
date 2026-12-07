
t = int(input())
 
for i in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
 
    count = 0
 
    for i in range(n-2, -1, -1):
 
        while arr[i] >= arr[i+1] and arr[i] > 0:
            arr[i] = arr[i] // 2
            count += 1
 
        if arr[i] >= arr[i+1]:
            count = -1
            break
 
    print(count)
