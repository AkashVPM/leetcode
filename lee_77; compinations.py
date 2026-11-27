class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        out = []
        path = []

        def bt_dfs(dig): 

            if len(path) == k: 
                out.append(path.copy())
                return 
            
            for i in range(dig,n+1): 
                path.append(i)
                bt_dfs(i+1)
                path.pop()
        
        bt_dfs(1)
        return out