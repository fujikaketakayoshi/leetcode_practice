class Solution:
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        m1 = [float('INF'), float('INF')]
        m2 = [float('-INF'), float('INF')]
        m3 = [float('INF'), float('-INF')]
        m4 = [float('-INF'), float('-INF')]
        area = 0
        for y, x, a, b in rectangles:
            m1[0] = min(m1[0], y)
            m1[1] = min(m1[1], x)
            m2[0] = max(m2[0], a)
            m2[1] = min(m2[1], x)
            m3[0] = min(m3[0], y)
            m3[1] = max(m3[1], b)
            m4[0] = max(m4[0], a)
            m4[1] = max(m4[1], b)
            area += (a - y) * (b - x)
            print((a - y) * (b - x))
        print(m1, m2, m3, m4)
        print(area)
        print((m4[0] - m1[0]) * (m4[1] - m1[1]))
        m1b = False
        m2b = False
        m3b = False
        m4b = False
        for y, x, a, b in rectangles:
            if [y, x] == m1:
                m1b = True
            if [a, x] == m2:
                m2b = True
            if [y, b] == m3:
                m3b = True
            if [a, b] == m4:
                m4b = True
        print(m1b, m2b, m3b, m4b)
        n = len(rectangles)
        chohuku = False
        for i in range(n):
            for j in range(i + 1, n):
                y1, x1, a1, b1 = rectangles[i]
                y2, x2, a2, b2 = rectangles[j]
                if (y1 < y2 < a1 and x1 < x2 < b1) or (y2 < y1 < a2 and x2 < x1 < b2):
                    chohuku = True
                    break
            if chohuku:
                break
        if chohuku:
            return False
        elif not (m1b and m2b and m3b and m4b):
            return False
        elif (m4[0] - m1[0]) * (m4[1] - m1[1]) != area:
            return False
        elif m1[0] == m3[0] and m1[1] == m2[1] and m4[0] == m2[0] and m4[1] == m3[1]:
            return True
        else:
            return False
        
        
