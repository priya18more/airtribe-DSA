def contain_duplicate(nums):
    N = len(nums)
    num_map = {}
    for i in range(N):
        if nums[i] in num_map:
            return True
        num_map[nums[i]] = i
    return False

print(contain_duplicate([1, 2, 3, 4, 5]))
print(contain_duplicate([1, 2, 3, 4, 5, 1]))

def contain_duplicate_2(nums):
    N = len(nums)
    num_set = set()
    for i in range(N):
        if nums[i] in num_set:
            return True
        num_set.add(nums[i])
    return False

print(contain_duplicate_2([1, 2, 3, 4, 5]))
print(contain_duplicate_2([1, 2, 3, 4, 5, 1]))

