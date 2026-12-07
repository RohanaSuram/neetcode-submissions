class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        def count(i_val, cur_sum):
            if i_val == len(nums) and cur_sum == target:
                return 1
            if i_val == len(nums):
                return 0
            if (i_val, cur_sum) in dp:
                return dp[(i_val, cur_sum)] 

            dp[(i_val, cur_sum)] = (
                count(i_val + 1, cur_sum + nums[i_val]) +
                count(i_val + 1, cur_sum - nums[i_val])
            )
            return dp[(i_val, cur_sum)] 
        return count(0,0)

            



        
        