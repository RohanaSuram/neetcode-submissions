class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        while l <= r:
            m = l + ((r-l) // 2)
            if (m - 1 < 0 or nums[m-1] != nums[m]) and (m + 1 == len(nums) or nums[m] != nums[m+1]):
                return nums[m]
            if m > 0 and nums[m-1] == nums[m]:
                if ((m-1)%2 != 0):
                    r = m - 2
                else:
                    l = m + 1
            if m < len(nums) - 1 and nums[m] == nums[m + 1]:
                if ((m)%2 != 0):
                    r = m - 1
                else:
                    l = m + 2

        