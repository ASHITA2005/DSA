class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        def transform(i, j):
            cur = board[i][j]
            count = 0
            neighbours = [(-1,0), (0, -1), (1, 0), (0, 1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
            for x, y in neighbours:
                ni, nj = i + x, j + y
                if 0 <= ni < m and 0 <= nj < n:
                    if board[ni][nj] == -1 or board[ni][nj] == 1:
                        count += 1
            if cur == 1:
                if count > 3 or count < 2:
                    board[i][j] = -1
            if cur == 0:
                if count == 3:
                    board[i][j] = 2
        for i in range(m):
            for j in range(n):
                transform(i, j)
        for i in range(m):
            for j in range(n):
                if board[i][j] == -1:
                    board[i][j] = 0
                if board[i][j] == 2:
                    board[i][j] = 1



        