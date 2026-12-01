from collections import defaultdict
from typing import List


class Solution:
    #brute
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)


        for i in range(9):
            for j in range(9):
                cell = board[i][j]
                if cell == '.':
                    continue

                box_index = (i//3)*3+j//3
                if cell in rows[i] or cell in cols[j] or cell in boxes[box_index]:
                    return False
                
                rows[i].add(cell)
                cols[j].add(cell)
                boxes[box_index].add(cell)
        return True




class Solution1:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        m :int = len(board)
        n : int = len(board[0])

        for i in range(m):
            seen = set()
            for j in range(n):
                e= board[i][j]
                if e==".":
                    continue
                if  e in seen :
                    print("horizontal ", i , j)
                    return False
                else:
                    seen.add(board[i][j])

        for i in range(n):
            seen = set()
            for j in range(m):
                e= board[j][i]
                if e==".":
                    continue
                if  e in seen :
                    print("vert ", i , j)
                    return False
                else:
                    seen.add(e)



        for i in range(m//3):
            for j in range(n//3):
                print("------")
                print(i,j)
                seen=set()
                for ii in range(i*3, i*3+3):
                    for jj in range(j*3, j*3+3):
                        e = board[ii][jj]
                        print(ii,jj, e,seen)
                        if e==".":
                            continue
                        if  e in seen :
                            print("sq ", i , j,seen)
                            return False
                        else:
                            seen.add(e)
        
        return True
    
board = [[".",".",".",".","5",".",".","1","."]
        ,[".","4",".","3",".",".",".",".","."]
        ,[".",".",".",".",".","3",".",".","1"]
        ,["8",".",".",".",".",".",".","2","."]
        ,[".",".","2",".","7",".",".",".","."]
        ,[".","1","5",".",".",".",".",".","."]
        ,[".",".",".",".",".","2",".",".","."]
        ,[".","2",".","9",".",".",".",".","."]
        ,[".",".","4",".",".",".",".",".","."]]

print(Solution().isValidSudoku(board))