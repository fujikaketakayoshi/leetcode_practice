class Solution:
    def validUtf8(self, data: list[int]) -> bool:
        n = len(data)
        bits = []
        for d in data:
            bits.append(format(d, '08b'))
        print(bits)

        l = 0
        while l < n:
            r = l
            bit1 = bits[l]
            if bit1[0:5] == '11110':
                r += 3
            elif bit1[0:4] == '1110':
                r += 2
            elif bit1[0:3] == '110':
                r += 1
            elif bit1[0] == '0':
                r += 0
            else:
                return False

            if n < r + 1:
                return False
            l += 1
            while l <= r:
                if bits[l][0:2] != '10':
                    return False
                l += 1
        return True
