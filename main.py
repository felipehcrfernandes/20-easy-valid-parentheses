class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"(": 1, ")": -1, "[": 2, "]": -2, "{": 3, "}": -3}
        stack = []
        for ch in s:
            if dic[ch] > 0:
                stack.append(ch)
            else:
                if stack and dic[ch] + dic[stack[-1]] == 0:
                    stack.pop()
                else:
                    return False
        return True if not stack else False


S = Solution()
s = "(){}}{"
print(S.isValid(s))
