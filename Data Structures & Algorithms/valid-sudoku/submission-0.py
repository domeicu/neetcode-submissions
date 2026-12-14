class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = [{} for _ in range(9)]
        sqrs = [{} for _ in range(9)]
        for i, r in enumerate(board):
            row = {}
            for j, c in enumerate(r):
                if c == '.':
                    continue
                s = 3 * int(i / 3) + int(j / 3)
                if row.get(c) == 1 or cols[j].get(c) == 1 or sqrs[s].get(c) == 1:
                    return False
                row[c] = 1
                cols[j][c] = 1
                sqrs[s][c] = 1
        return True