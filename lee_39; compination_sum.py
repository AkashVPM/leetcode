class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        
        candidates.sort()
        out = []
        val = []

        def bt_dfs(start,total): 
            if total == target:
                out.append(val.copy())
                return
            
            for i in range(start,len(candidates)): 
                if total+candidates[i] > target:
                    break
                val.append(candidates[i])
                bt_dfs(i,total+candidates[i])
                val.pop()
        
        bt_dfs(0,0)
        return out


a = Solution()
candidates = [2, 3, 6, 7]
target = 7
print(a.combinationSum(candidates = [2, 3, 6, 7],target = 7))