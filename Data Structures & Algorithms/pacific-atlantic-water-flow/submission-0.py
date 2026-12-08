class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        Atlantic = set()
        Pacific = set()
        res = []

        rows = len(heights)
        cols = len(heights[0])

        def dfs(r, c, seen, prevHeight):
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            if (r, c) in seen:
                return

            if heights[r][c] < prevHeight:
                return

            seen.add((r, c))

            dfs(r + 1, c, seen, heights[r][c])
            dfs(r, c - 1, seen, heights[r][c])
            dfs(r, c + 1, seen, heights[r][c])
            dfs(r - 1, c, seen, heights[r][c])

        # Top and bottom borders
        for c in range(cols):
            dfs(0, c, Pacific, heights[0][c])
            dfs(rows - 1, c, Atlantic, heights[rows - 1][c])

        # Left and right borders
        for r in range(rows):
            dfs(r, 0, Pacific, heights[r][0])
            dfs(r, cols - 1, Atlantic, heights[r][cols - 1])

        # Find cells that can reach both oceans
        for r in range(rows):
            for c in range(cols):
                if (r, c) in Pacific and (r, c) in Atlantic:
                    res.append([r, c])

        return res