class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return []
        str_map = {}
        for word in strs:
            sorted_word = str(sorted(word))
            if sorted_word not in str_map:
                str_map[sorted_word] = []
            str_map[sorted_word].append(word)
        return list(str_map.values())
