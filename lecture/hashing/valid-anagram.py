def validAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    map_s = {}
    map_t = {}
    for char in s:
        map_s[char] = map_s.get(char, 0) + 1
    for char in t:
        map_t[char] = map_t.get(char, 0) + 1
    
    if len(map_s) != len(map_t):
        return False

    for key,value in map_s.items():
        if key not in map_t or map_t[key] != value:
            return False

    return True

def validAnagram3(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    map_s = {}
    for char in s:
        map_s[char] = map_s.get(char, 0) + 1

    for char in t:
        if char in map_s:
            map_s[char] -= 1
            if map_s[char] == 0:
                del map_s[char]
        else:
            return False
    return len(map_s) == 0



def validAnagram2(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    hash_map = [0] * 26
    for char in s:
        hash_map[ord(char) - ord('a')] += 1
    for char in t:
        hash_map[ord(char) - ord('a')] -= 1

    return all(count == 0 for count in hash_map)

print(validAnagram("anagram", "nagaram"))
print(validAnagram("rat", "car"))
print(validAnagram2("anagram", "nagaram"))
print(validAnagram2("rat", "car"))
print(validAnagram3("anagram", "nagaram"))
print(validAnagram3("rat", "car"))