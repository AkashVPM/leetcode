class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:

        candidates.sort()
        out =[] 
        path = []

        def dfs(start,total): 
            if total == target: 
                out.append(path.copy())
                return
            
            for i in range(start,len(candidates)): 
                if candidates[i] > target: 
                    break
                
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                
                new_total = total + candidates[i]
                if new_total > target: 
                    continue
                
                path.append(candidates[i])
                dfs(i+1,new_total)
                path.pop()

        dfs(0,0)  
        return out
        