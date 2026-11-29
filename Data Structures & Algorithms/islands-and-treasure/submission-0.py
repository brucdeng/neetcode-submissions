from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        inf = 2147483647
        queue = deque()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]==0:
                    queue.append((r,c))
        while queue:
            r,c = queue.popleft()
            nei = [(r+1, c), (r-1,c), (r, c+1), (r, c-1)]
            for nr, nc in nei:
                if 0<= nr < len(grid) and 0 <= nc < len(grid[0]):
                    if grid[nr][nc] != inf:
                        continue
                    grid[nr][nc] = 1 + grid[r][c]
                    queue.append((nr, nc))
        
                