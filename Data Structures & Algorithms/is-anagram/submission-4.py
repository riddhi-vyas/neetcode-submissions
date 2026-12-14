class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if not s and not t:
            return True
        if not s or not t:
            return False
        s_map = {}
        for ch in s:
            if ch not in s_map:
                s_map[ch] = 1
            else:
                s_map[ch] += 1
        for ch in t:
            if ch not in s_map:
                return False
            else:
                s_map[ch] -= 1
        for count in s_map.values():
            if count != 0:
                return False
        return True