class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
    
    def helper(self, nums):
        rob1, rob2 = 0, 0
        for n in nums:
            curr = max(n + rob2, rob1)
            rob2 = rob1
            rob1 = curr
        return rob1