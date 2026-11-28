class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # multisource bfs 
        # start from all 2s in q 
        # every timestep turn all neighbor fruits rotten

        # breaking condition - nothing got added to queue 
        # recheck grid. if any 1 remaining return -1
        # else return minutes elapsed


        if grid is None or not grid:
            return 0

        rows,cols = len(grid), len(grid[0])

        q = deque()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
        
        if len(q) == 0:
            # no rotten fruits
            for i in range(rows):
                for j in range(cols):
                    if grid[i][j] == 1:
                        return -1
            return 0
        
        mins = 0
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        while q:
            # print(f"q size was {len(q)}")
            mins += 1
            print("\n")
            for _ in range(len(q)):
                r,c = q.popleft()
                for dx,dy in directions:
                    nr,nc = r+dx,c+dy
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2 #rot the fruit
                        print(f"rotting {nr,nc} at min {mins}")
                        q.append((nr,nc))
            

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1
        
        return mins-1
