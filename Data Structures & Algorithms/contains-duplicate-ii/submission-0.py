class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dic = defaultdict(int)
        left = 0
        right = 0
        while right < len(nums):
            if dic[nums[right]] > 0:
                return True
            dic[nums[right]]+=1
            right+=1
            if right-left > k:
                dic[nums[left]]-=1
                left+=1
        return False
            