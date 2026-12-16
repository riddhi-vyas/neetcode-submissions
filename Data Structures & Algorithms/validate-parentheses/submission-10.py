class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return True
        pairs = {
            '}': '{',
            ']': '[',
            ')': '('
        }
        stack = []
        for i in s:
            if i not in pairs:
                stack.append(i)
            else:
                if not stack or stack[-1] != pairs[i]:
                    return False
                stack.pop()
        return not stack