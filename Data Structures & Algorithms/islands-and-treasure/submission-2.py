from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return

        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        INF = 2147483647
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j))

        dist = 1
        while q:
            for _ in range(len(q)):
                row, col = q.popleft()

                for dx, dy in directions:
                    new_row, new_col = row + dx, col + dy

                    if (
                        0 <= new_row < rows
                        and 0 <= new_col < cols
                        and grid[new_row][new_col] == INF
                    ):
                        grid[new_row][new_col] = dist
                        q.append((new_row, new_col))

            dist += 1