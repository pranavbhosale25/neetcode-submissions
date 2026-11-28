class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # replace each land cell with distance to closest treasure

        if grid is None:
            return None
        
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] != 0:
                    continue
                q = deque()
                q.append((i,j))
                dist = 1
                while q:
                    for k in range(len(q)):
                        row,col = q.popleft()
                        for dx, dy in directions:
                            new_row,new_col = row+dx,col+dy
                            if 0 <= new_row < len(grid) and 0<= new_col < len(grid[0]) and grid[new_row][new_col] > dist :
                                grid[new_row][new_col] = min(dist,grid[new_row][new_col])
                                q.append((new_row,new_col))
                    dist += 1
                
