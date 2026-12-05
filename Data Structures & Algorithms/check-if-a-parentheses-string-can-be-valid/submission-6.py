class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        stack = []
        unlocked = []
        if len(s) % 2 != 0:
            return False
        for i in range (len(s)):
            if s[i] == '(':
                if locked[i] == "1":
                    stack.append(i)
                else:
                    unlocked.append(i)
            if s[i] == ')':
                if locked[i] == "1":
                    if len(stack) > 0:
                        stack.pop()
                    elif len(unlocked) > 0:
                        unlocked.pop()
                    else:
                        return False
                else:
                    unlocked.append(i)
        if len(stack) == 0:
            if len(unlocked) % 2 == 0:
                return True
        
        while stack and unlocked:
            if stack[-1] < unlocked[-1]:
                stack.pop()
                unlocked.pop()
            else:
                return False

        return len(stack) == 0

       