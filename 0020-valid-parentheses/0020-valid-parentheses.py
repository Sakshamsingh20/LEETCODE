class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        for ch in s:
            if ch in pairs.values():
                stack.append(ch)
            else:
                if not stack:
                    return False
                if stack[-1] == pairs[ch]:
                    stack.pop()
                else:
                    return False
        return len(stack) == 0
        