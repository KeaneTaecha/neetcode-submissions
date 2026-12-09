class Solution:
    def hasDuplicate(self, group):
        for items in group:
            seen = set()
            for element in items:
                if element != '.' and element in seen:
                    return True
                else:
                    seen.add(element)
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
        
        if self.hasDuplicate(board):
            return False
        if self.hasDuplicate(board_column):
            return False
        if self.hasDuplicate(board_box):
            return False
        return True