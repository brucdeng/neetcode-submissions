import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {}
        for task in tasks:
            freq[task] = 1 + freq.get(task, 0)
        heap = [(-freq[c], c) for c in freq]
        time = 0
        heapq.heapify(heap)
        queue = deque()
        while heap or queue:
            time+=1
            if heap:
                count, c = heapq.heappop(heap)
                count+=1
                if count != 0:
                    queue.append((time+n, count, c))
            else:
                time = queue[0][0]
                item = queue.popleft()
                heapq.heappush(heap, (item[1], item[2]))
                continue
            if queue:
                if time == queue[0][0]:
                    item = queue.popleft()
                    heapq.heappush(heap, (item[1], item[2]))
        return time
        