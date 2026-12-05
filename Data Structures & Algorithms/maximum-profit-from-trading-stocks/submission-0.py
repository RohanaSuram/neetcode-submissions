class Solution:
    def maximumProfit(self, present: List[int], future: List[int], budget: int) -> int:
        dp = [0] * (budget + 1)

        for i in range(len(present)):
            cost = present[i]
            profit = future[i] - present[i]
            for b in range(budget, cost - 1, -1):
                dp[b] = max(dp[b], profit + dp[b - cost])
        return dp[budget]