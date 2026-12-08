class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        row = len(matrix)
        col = len(matrix[0])

        set_row = set()
        set_col = set()
        
        for r in range(row):
            for c in range(col):
                if matrix[r][c] == 0:
                    set_row.add(r)
                    set_col.add(c)
        
        for r in range(row):
            for c in range(col):
                if r in set_row or c in set_col:
                    matrix[r][c] = 0
                    
        