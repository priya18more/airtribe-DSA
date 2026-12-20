def partition_labels(s: str) -> list[int]:
    last_occurrence = {char: index for index, char in enumerate(s)}

    partition_start = 0
    partition_end = 0
    result = []

    for i in range(len(s)):
        current_char = s[i]
        partition_end = max(partition_end, last_occurrence[current_char])
        if i == partition_end:
            result.append(partition_end - partition_start + 1)
            partition_start = i + 1
    return result

print(partition_labels("abacaba"))
print(partition_labels("ababcbacadefegdehijhklij"))