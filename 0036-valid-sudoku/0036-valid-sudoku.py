import math as m
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        taille = int(m.sqrt(len(board)))
        column  = [set() for _ in range(len(board))]
        rows = [ set() for _ in range(len(board))]
        square = [[set() for _ in range(taille)] for _ in range(taille)]
        for i in range(9):
            for j in range(9):
                if(board[i][j] == '.'):
                    continue
                if (board[i][j] in column[j] or board[i][j] in rows[i] or board[i][j] in square[i // 3][j // 3]):
                    return False
                else:
                        column[j].add(board[i][j])
                        rows[i].add(board[i][j])
                        square[i // 3][j // 3].add(board[i][j])
        return True
