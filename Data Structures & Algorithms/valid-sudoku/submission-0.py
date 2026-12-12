class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        digits = ['1','2','3','4','5','6','7','8','9']
        def row():
            for row in board:
                dic = set()
                for el in row:
                    if el in  digits and (el in dic):
                        return False
                    dic.add(el)
            return True

        def column():
            i = 0
            while i < 9:
                dic = set()
                j = 0
                while j < 9:
                    if board[j][i] in digits and (board[j][i] in dic):
                        return False
                    dic.add(board[j][i])
                    j += 1
                i += 1
            return True
        
        def grid():
            y = 0
            while y < 9:
                dic = set()
                x = 0
                while x < 9:
                    i = y
                    dic = set()
                    while i - y < 3:
                        j = x
                        while j - x < 3:
                            if board[i][j] in digits and (board[i][j] in dic):
                                return False
                            dic.add(board[i][j])
                            j += 1
                        i += 1
                    x += 3
                y += 3
            return True
        
        return row() and column() and grid()