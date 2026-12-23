class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        arr = ""
        str1 = []
        for num in digits:
            arr += str(num)
        num = int(arr)
        num += 1
        arr = str(num)
        for n in arr:
            str1.append(int(n))
        return (str1)


        