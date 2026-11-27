'''
Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.
A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

Example 1:
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]

Example 2:
Input: digits = "2"
Output: ["a","b","c"]
'''

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        d = {1:"", 2:"abc", 3:"def", 4:"ghi", 5:"jkl", 6:"mno", 7:"pqrs", 8:"tuv", 9:"wxyz"}
        out = [""]
        for i in digits:
            temp = []
            for j in out:
                for k in d[int(i)]:
                    temp.append(j+k)
            out = temp
        return out
        
        # back tracking
        out =[]
        path = []
        def bt_dfs(index): 
            if index == len(digits): 
                out.append("".join(path))
                return

            for i in d[int(digits[index])]:
                path.append(i)
                bt_dfs(index+1)
                path.pop()
        
        
        bt_dfs(0)
        return out