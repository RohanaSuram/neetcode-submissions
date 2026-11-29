class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}
        for i in range(len(nums)):
            if (target - nums[i]) in hashset:
                difference = target - nums[i]
                return [hashset[difference], i];
            else:
                hashset[nums[i]] = i;

        