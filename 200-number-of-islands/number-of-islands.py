class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def bfs(i,j,grid):
            m = len(grid)
            n = len(grid[0])
            q = deque()
            q.append([i,j])
            grid[i][j]='0'
            r = [-1,1,0,0]
            c = [0,0,1,-1]
            while len(q)!=0:
                current = q.popleft()
                for k in range(4):
                    dr = r[k] + current[0]
                    dc = c[k] + current[1]
                    if(dr>=0 and dr<m and dc>=0 and dc<n and grid[dr][dc]!='0'):
                        q.append([dr,dc])
                        grid[dr][dc] = '0'
        ans = 0   
        m = len(grid)
        n = len(grid[0])
        for i in range(m):
            for j in range(n):
                if(grid[i][j]=='1'):
                    ans += 1
                    bfs(i,j,grid)
        return ans




            
        