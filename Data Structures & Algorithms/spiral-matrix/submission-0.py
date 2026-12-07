class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []

        left = 0
        right = len(matrix[0])
        top = 0
        bottom = len(matrix)

        while left < right and top < bottom:
            #move right
            for col in range(left, right):
                result.append(matrix[top][col])
            top += 1

            #move bottom
            for row in range(top, bottom):
                result.append(matrix[row][right-1])
            right -= 1

            if not (left < right and top < bottom):
                break 

            #move left
            for col in range(right - 1, left - 1, - 1):
                result.append(matrix[bottom - 1][col])
            bottom -= 1

            #move up
            for row in range(bottom - 1, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

        return result
