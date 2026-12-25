class Solution:
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        minX = minY = float('inf')
        maxX = maxY = float('-inf')

        area = 0
        corners = set()

        for x1, y1, x2, y2 in rectangles:
            minX = min(minX, x1)
            minY = min(minY, y1)
            maxX = max(maxX, x2)
            maxY = max(maxY, y2)

            area += (x2 - x1) * (y2 - y1)

            for p in [(x1, y1), (x1, y2),
                      (x2, y1), (x2, y2)]:
                if p in corners:
                    corners.remove(p)
                else:
                    corners.add(p)

        outer_area = (maxX - minX) * (maxY - minY)

        outer_corners = {
            (minX, minY),
            (minX, maxY),
            (maxX, minY),
            (maxX, maxY)
        }

        return area == outer_area and corners == outer_corners