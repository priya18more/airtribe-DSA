def max_length_sub_array_non_duplicate(s: str) -> int:
    N = len(s)
    start = 0
    max_len = 0
    char_map = {}

    for end in range(N):
        curr = s[end]
        char_map[curr] = char_map.get(curr, 0) + 1

        while len(char_map) != (end-start+1):
            left = s[start]
            char_map[left] -= 1
            if char_map[left] == 0:
                del char_map[left]
            start += 1
        max_len = max(max_len, end-start+1)
    return max_len

print(max_length_sub_array_non_duplicate("abcabcbb"))
print(max_length_sub_array_non_duplicate("bbbbb"))
print(max_length_sub_array_non_duplicate("pwwkew"))