def prefix_sum(arr):
    N = len(arr)
    prefix_sum = [0] * N
    prefix_sum[0] = arr[0]
    for i in range(1, N):
        prefix_sum[i] = prefix_sum[i-1] + arr[i]
    return prefix_sum

arr = [1, 2, 3, 4, 5]
print(prefix_sum(arr))