class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l, r = 0, 0
        bestFrequency = 0
        count = {}
        while r < len(fruits):
            count[fruits[r]] = 1 + count.get(fruits[r], 0)
            if len(count) > 2:
                count[fruits[l]] -= 1
                if count[fruits[l]] == 0:
                    del count[fruits[l]]
                l += 1
            bestFrequency = max(bestFrequency, r - l + 1)
            r += 1
        return bestFrequency

        #0
        #0
        #0
        # r = 2, count 0 = 1, count 1 = 1, count 2 = 1
        