class Solution:
    def climbStairs(self, n: int) -> int:
        stars = {0:1,1:2}

        for i in range(n): 
            if i in stars: continue 

            current = stars[i-1] + stars[i-2]
            stars[i] = current 
        
        return stars[n-1]

    def climbStairs_rec(self, n: int) -> int: 
        if n == 1: 
            return 1 
        if n == 2: 
            return 2 

        val =  self.climbStairs(n-1) + self.climbStairs(n-2)
        return val


a = Solution()
print(a.climbStairs(5))