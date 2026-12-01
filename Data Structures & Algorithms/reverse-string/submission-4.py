class Solution:
    def reverseString(self, s: List[str]) -> None:
        right = len(s) - 1
        for i in range(len(s)//2):
            temp = s[i]
            s[i] = s[right]
            s[right] = temp
            right -= 1
            print(s)
        return s

       