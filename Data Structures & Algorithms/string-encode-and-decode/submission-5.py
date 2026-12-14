class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        result = ""
        for word in strs:
            result = result + str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        start = 0
        decoded = []
        while start < len(s):
            end = start
            while s[end] != "#":
                end += 1
            item_len = int(s[start:end])
            decoded.append(s[end+1:end+item_len+1])
            start = end + item_len + 1
        return decoded