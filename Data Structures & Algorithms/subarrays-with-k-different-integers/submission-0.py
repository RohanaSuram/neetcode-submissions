class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        #count  how many sub arrays u can do w largest widnow
        l = 0 
        r = 0
        index = 0
        counter = 0
        hashMap = {}
        remove = 0
        for r in range(len(nums)):
            hashMap[nums[r]] = 1 + hashMap.get(nums[r], 0)
            while len(hashMap) > k:
                if len(hashMap) > k:
                    hashMap[nums[l]] -= 1
                
                if hashMap[nums[l]] <= 0:
                    del hashMap[nums[l]]
                
                l += 1
                remove = 0

            while hashMap[nums[l]] > 1:
                hashMap[nums[l]] -= 1
                l += 1
                remove += 1
            
            if len(hashMap) == k:
                counter += remove + 1
        
        return counter


            
