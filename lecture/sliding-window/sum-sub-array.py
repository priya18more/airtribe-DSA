def sum_sub_array(nums, k):
    N = len(nums)
    window_sum = 0
    start = 0
    result = []
    for end in range(N):
        window_sum += nums[end]

        if end - start + 1 == k:
            result.append(window_sum)
            window_sum -= nums[start]
            start += 1
    return result

print(sum_sub_array([1, 2, 3, 4, 5], 3))