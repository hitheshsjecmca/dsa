class Solution(object):
    def numIslands(self, grid):

        row=len(grid)
        cols=len(grid[0])

        count=0

        def dfs(r,c):
            if r<0 or c<0 or r>=row or c>=cols or grid[r][c]=="0":
                return
            
            grid[r][c]="0"

            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)


        for r in range(row):
            for c in range(cols):
                if grid[r][c]=="1":
                    count+=1

                    dfs(r,c)

        return count
        