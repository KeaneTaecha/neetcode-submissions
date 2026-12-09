class Solution:
    def hasDuplicate(self, group):
        seen = set()
        
        for item in group:
            if item != '.' and item in seen:
                return True
            else:
                seen.add(item)
        return False

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        print("Column:")
        board_column = []
        for i in range(9):
            column = []
            for j in range(9):
                column.append(board[j][i])
            board_column.append(column)
            print(column)

        print("Box:")
        board_box = []
        column_add = 0
        row_add = 0
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                box = []
                for k in range(3):
                    for l in range(3):
                        box.append(board[k + i][l + j])
                board_box.append(box)
                print(box)
                column_add = j
            row_add = i
        
        for row in board:
            if self.hasDuplicate(row) == True:
                return False
        for col in board_column:
            if self.hasDuplicate(col) == True:
                return False
        for box in board_box:
            if self.hasDuplicate(box) == True:
                return False
        return True