def equilibrium_point(arr):
    N = len(arr)
    prefix_sum = [0] * N
    prefix_sum[0] = arr[0]
    for i in range(1, N):
        prefix_sum[i] = prefix_sum[i-1] + arr[i]
    
    for i in range(1, N):
        if prefix_sum[i-1] == prefix_sum[N-1] - prefix_sum[i]:
            return i
    return -1

arr = [5, -2, 3, -2, 5]
print(equilibrium_point(arr))