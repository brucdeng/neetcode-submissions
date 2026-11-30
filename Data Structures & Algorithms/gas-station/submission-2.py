class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start = 0
        count = 0
        net = [g - c for g, c in zip(gas, cost)]
        if sum(net) < 0:
            return -1
        for i in range(len(gas)):
            count += net[i]
            if count < 0:
                count = 0
                start = i+1
        return start
            