class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"(" : 1, ")": -1, "[":2, "]":-2,"{":3,"}":-3}
        stack = []
        for idx, c in enumerate(s):
            if dic[c] > 0:
                stack.append(c)
            elif dic[c] < 0:
                if abs(dic[c]) != stack.pop():
                    return False
                else:
                    stack.pop()
        return True

S = Solution()
s = "[]"
print(S.isValid(s))