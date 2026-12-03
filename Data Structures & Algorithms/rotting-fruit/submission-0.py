
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [
            [1, 0],
            [0, 1],
            [-1, 0],
            [0, -1]
        ]

        queue = []
        verticalBorder = len(grid)
        fresh = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    queue.append([i, j])
                elif grid[i][j] == 1:
                    fresh += 1

        minutes = 0

        while queue and fresh > 0:
            size = len(queue)

            for _ in range(size):
                i, j = queue.pop(0)

                for direction in directions:
                    neighbV = i + direction[0]
                    neighbH = j + direction[1]

                    if neighbV < 0 or neighbV >= verticalBorder:
                        continue

                    if neighbH < 0 or neighbH >= len(grid[neighbV]):
                        continue

                    if grid[neighbV][neighbH] == 1:
                        grid[neighbV][neighbH] = 2
                        queue.append([neighbV, neighbH])
                        fresh -= 1

            minutes += 1

        return minutes if fresh == 0 else -1
