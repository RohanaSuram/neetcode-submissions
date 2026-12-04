class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        str1 = []
        stack = []
    
        def backtracking(countopen, countclosed):
            if countopen == countclosed == n:
                str1.append("".join(stack))
                return

            if countopen < n:
                stack.append("(")
                backtracking(countopen + 1, countclosed)
                stack.pop()

            if countclosed < countopen:
                stack.append(")")
                backtracking(countopen, countclosed + 1)
                stack.pop()
        
        backtracking(0,0)
        return str1