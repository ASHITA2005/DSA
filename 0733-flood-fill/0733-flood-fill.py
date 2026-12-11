class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        m = len(image)
        n = len(image[0])
        orignal = image[sr][sc]
        if color == orignal:
            return image
        def transform(i, j):
            image[i][j] = color
            neighbours = [(-1, 0), (1, 0), (0, 1), (0, -1)]
            for x, y in neighbours:
                if 0 <= i + x < m and 0 <= j + y < n:
                    neighbour_color = image[i+x][j+y]
                    if neighbour_color == orignal:
                        transform(i+x, j+y)
                       
        transform(sr, sc)
        return image
                    


        