class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:

        col_used = set()
        out = []
        place = []
        check_1 = set() # row + col
        check_2 = set() # row - col

        def bt_dfs(row): 
            if row == n :  # return if all queen is placed 
                out.append(place.copy())
                return 

            queen=['.' for i in range(n)]
            for col in range(n): 
                # logic to check queenn can be placed 

                if row + col in check_1 or row - col in check_2 or col in col_used: 
                    continue 
                
                col_used.add(col)
                check_1.add(row+col)
                check_2.add(row-col)

                queen[col] = 'Q'
                queen_str = "".join(queen)
                place.append(queen_str)

                bt_dfs(row+1)

                # removing the last added things
                check_1.remove(row+col)
                check_2.remove(row-col)
                col_used.remove(col)
                queen[col] = '.'
                place.pop()
            
        bt_dfs(0)
        return out

# approch 2 
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:

        col_used = set()
        out = []
        place = [['.' for _ in range(n)] for _ in range(n)]
        check_1 = set() # row + col
        check_2 = set() # row - col

        def bt_dfs(row): 
            if row == n :  # return if all queen is placed 
                out.append(["".join(r) for r in place])
                return 

            for col in range(n): 
                # logic to check queenn can be placed 

                if row + col in check_1 or row - col in check_2 or col in col_used: 
                    continue 
                
                col_used.add(col)
                check_1.add(row+col)
                check_2.add(row-col)

                # queen[col] = 'Q'
                # queen_str = "".join(queen)
                print(row,col)
                place[row][col] = 'Q'

                bt_dfs(row+1)

                # removing the last added things
                check_1.remove(row+col)
                check_2.remove(row-col)
                col_used.remove(col)
                # queen[col] = '.'
                place[row][col] = '.'
                # place.pop()
            
        bt_dfs(0)
        return out

a = Solution()
print(a.solveNQueens(n=4))