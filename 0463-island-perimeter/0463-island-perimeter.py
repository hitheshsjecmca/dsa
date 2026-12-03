class Solution(object):
    def islandPerimeter(self, grid):

        row=len(grid)
        cols=len(grid[0])


        def dfs(r,c):
            if r<0 or c<0 or r>=row or c>=cols or grid[r][c]==0:
                return 1

            if grid[r][c]==2:
                return 0
            grid[r][c]=2

            p=0

            p+=dfs(r+1,c)
            p+=dfs(r-1,c)
            p+=dfs(r,c+1)
            p+=dfs(r,c-1)

            return p


        for r in range(row):
            for c in range(cols):
                if grid[r][c]==1:
                    return dfs(r,c)

        return 0

