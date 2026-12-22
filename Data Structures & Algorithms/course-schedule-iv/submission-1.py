class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = {}
        res = []
        for a, b in prerequisites:
            if a not in adj:
                adj[a] = [b]
            else:
                adj[a].append(b)
        for u, v in queries:
            queue = deque([u])
            visited = set()
            found = False
            while queue:
                cur = queue.popleft()
                if cur in adj and cur not in visited:
                    visited.add(cur)
                    for course in adj[cur]:
                        if course==v:
                            found = True
                            break
                        queue.append(course)
                if found:
                    break
            res.append(found)
        return res
                