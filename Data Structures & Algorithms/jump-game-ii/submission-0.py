class Solution:
    def jump(self, nums: List[int]) -> int:
        #calculate the largest length u can jump.
        #then calcualte for loop with l and r is indiciations inside
        #then reclaculate l and r
        jumps = 0
        l,r = 0, 0
        farthest = 0
        while r < len(nums) - 1:
            if len(nums) == 1:
                return jumps
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            l = r + 1
            r = farthest
            jumps += 1
        return jumps







        