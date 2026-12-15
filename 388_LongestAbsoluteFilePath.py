class Solution:
    def lengthLongestPath(self, input: str) -> int:
        stack = []
        ans = 0

        for line in input.split('\n'):
            depth = line.count('\t')
            name = line.lstrip('\t')

            while len(stack) > depth:
                stack.pop()

            stack.append(name)

            if '.' in name:
                path = '/'.join(stack)
                ans = max(ans, len(path))

        return ans