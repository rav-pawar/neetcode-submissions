class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        
        ROWS = len(matrix)
        COLS = len(matrix[0])
        
        newmat = [[0 for _ in range(COLS)] for _ in range(ROWS)]
        for r in range(ROWS):
            for c in range(COLS):
                newmat[c][COLS-1-r]=matrix[r][c]
        
        # for r in range(ROWS):
        #     for c in range(COLS/2):
        #         newmat[r][c],newmat[r][c]         
        for r in range(ROWS):
            for c in range(COLS):
                matrix[r][c]=newmat[r][c]
        print(newmat)
                
