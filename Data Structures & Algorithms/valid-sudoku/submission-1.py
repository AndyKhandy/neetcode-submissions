class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # we have a 9 x 9 grid where we don't want duplicates in each row or column or 3x3 box

        rows = defaultdict(set)   # we want row number: set
        columns = defaultdict(set) # we want column number: set
        boxes = defaultdict(set) # we want (boxRow, boxCol): set. We will treat the 3x3 boxes as being a specific index in a 3x3 grid where (0,0) would represent the first 3x3 box in the top left

        # we can set it to 9 since we know the row and cols length
        for i in range(9):
            for j in range(9):
                value = board[i][j]
                if(value == '.'):
                    continue

                boxPos = (i//3, j//3) # we want to get the box position via this form
                # for example the index (3,2) would corresond to box 1 we can do that by // 3 to get the decimal value so (1,0)

                #3 chcek if duplicates
                if value in rows[i]:
                    return False
                if value in columns[j]:
                    return False
                if value in boxes[boxPos]:
                    return False
                
                # we want to add the value to the sets for future lookup to see if duplicates
                rows[i].add(value)
                columns[j].add(value)
                boxes[boxPos].add(value)

        return True
                
                