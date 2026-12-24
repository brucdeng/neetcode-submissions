class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = float('inf')
        curSum = 0
        l = 0
        r = 0
        while r < len(nums):
            if curSum < target:
                curSum += nums[r]
                r+=1
            while curSum >= target:
                curSum -= nums[l]
                ans = min(ans, r-l)
                l+=1
        if ans==float('inf'):
            return 0
        return ans
