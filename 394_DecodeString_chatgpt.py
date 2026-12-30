class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for c in s:
            if c != ']':
                stack.append(c)
                continue

            chars = []
            while stack[-1] != '[':
                chars.append(stack.pop())
            stack.pop()  # '[' を取り除く

            digits = []
            while stack and stack[-1].isdigit():
                digits.append(stack.pop())

            text = ''.join(reversed(chars))
            num = int(''.join(reversed(digits)))
            stack.append(text * num)

        return ''.join(stack)

s = Solution()
print(s.decodeString("3[a]2[bc]"))
print(s.decodeString("3[a2[c]]"))