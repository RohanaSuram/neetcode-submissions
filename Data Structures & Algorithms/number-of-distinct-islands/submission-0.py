class Solution:
    def numDistinctIslands(self, grid: List[List[int]]) -> int:
        #goal of the distinct islands its to first find the islands then see how many of them are also distinct. so need to find a way to find al islands and then save foudn sialdns to a set so that as we keeps earching whole grid if any other island looks same shape we do not duplicate the number of islands w the same shape. so lookinga t it u can islands that have the same shape have same grid matric so by doing cordiante substraction should be able to save only shape.
        #ok lets get started w defining peramters of dfs and then regular function calls
        def dfs(row, col):
            if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]):
                return
            if (row,col) in seen or not grid[row][col]:
                return
            seen.add((row, col))
            current_island.add((row - row_origin, col - col_origin))
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)
        
        seen = set()
        unique_island = set()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                current_island = set()
                row_origin = row
                col_origin = col 
                dfs(row, col)
                if current_island:
                    unique_island.add(frozenset(current_island))
        return len(unique_island)







