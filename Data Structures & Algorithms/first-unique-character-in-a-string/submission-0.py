class Solution:
    def firstUniqChar(self, s: str) -> int:
        hashmap = {}
        for i in range(len(s)):
            hashmap[s[i]] = (1 + hashmap.get(s[i], (0,0))[0], i)
        
        for key in hashmap:
            if hashmap[key][0] < 2:
                return hashmap[key][1]
        return -1

        