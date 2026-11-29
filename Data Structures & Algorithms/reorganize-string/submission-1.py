class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = {}
        for c in s:
            freq[c] = 1 + freq.get(c, 0)
        heap = [(-freq[c], c) for c in freq]
        heapq.heapify(heap)
        ans = ""
        prev = None
        while heap or prev:
            if prev and not heap:
                return ""
            count, c = heapq.heappop(heap)
            ans += c
            count +=1
            if prev:
                heapq.heappush(heap, prev)
                prev = None
            if count != 0:
                prev = (count, c)
        return ans