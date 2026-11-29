from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        adj = {}
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]:
                    adj[(r,c)] = []
                    nei = [(r+1,c), (r-1, c), (r, c+1), (r, c-1)]
                    for row, col in nei:
                        if 0 <= row <= len(grid)-1 and 0 <= col <= len(grid[0])-1 and grid[row][col]:
                            adj[(r,c)].append((row, col))
        queue = deque()
        visited = set()
        ans = 0
        for cell in adj:
            if cell in visited:
                continue
            temp = 0
            queue.append(cell)
            visited.add(cell)
            while queue:
                cur = queue.popleft()
                for n in adj[cur]:
                    if n not in visited:
                        visited.add(n)
                        queue.append(n)
                temp+=1
            ans = max(ans, temp)
        return ans