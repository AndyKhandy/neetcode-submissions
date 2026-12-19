class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
                # we are given a matrix with m rows and n cols
        # 1 represents land and 0 represents water 
        # return the number of islands
        # islands is surrounded by water and is formed by connecting
        # adjacent lands horizontally or vertically

        # let's use a grid and BFS here
        visisted = set()
        rows = len(grid)
        cols = len(grid[0])
        islands = 0

        directions = [
            (1,0), (-1,0), (0,1), (0,-1)
        ]

        for i in range(rows):
            for j in range(cols):
                if (i,j) in visisted or grid[i][j] == '0':
                    continue
                # we know that the grid value is a '1' and hasn't been explored yet. Now we perform BFS on it
                queue = deque([(i,j)])
                visisted.add((i,j))
                islands += 1

                while queue:
                    # we keep track of the vertices here
                    r,c = queue.popleft()

                    for dr, dc in directions:
                        newR = r + dr
                        newC = c + dc
                        if 0 <= newR < rows and 0 <= newC < cols:
                            # it fits in the bounds and be considered
                            if (newR, newC) not in visisted and grid[newR][newC] == '1':
                                visisted.add((newR,newC))
                                queue.append((newR,newC))
        return islands