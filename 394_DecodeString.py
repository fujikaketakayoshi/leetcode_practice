class Solution:
    def decodeString(self, s: str) -> str:        
        stack = []
        for i, c in enumerate(s):
            if c != ']':
                stack.append(c)
            else:
                char = ''
                num = ''
                while stack and num == '':
                    if stack[-1].isalpha():
                        char = stack[-1] + char
                        stack.pop()
                    elif stack[-1] == '[':
                        stack.pop()
                        # print(stack)
                        while stack and stack[-1].isnumeric():
                            # print(stack[-1])
                            num = stack[-1] + num
                            stack.pop()
                string = char * int(num)
                stack.append(string)
        print(stack)
        return ''.join(stack)
                

s = Solution()
print(s.decodeString("3[a]2[bc]"))
print(s.decodeString("3[a2[c]]"))