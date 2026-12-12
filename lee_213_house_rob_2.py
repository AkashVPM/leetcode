class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1: 
            return nums[0]
        
        def help(num):     
            n =  len(num) 
            if n == 1: 
                return num[0]

            dp = [0] * n
            dp[0] = num[0]
            dp[1] = max(num[0], num[1])

            for i in range(2,n): 
                dp[i] = max(num[i]+dp[i-2], dp[i-1])
            
            return dp[-1]
        
        return max(help(nums[:-1]), help(nums[1:]))

    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1: 
            return nums[0]
        
        def help(num):
            n = len(num)

            if n == 1: 
                return num[0]  

            prev1, prev2 = 0,0

            for i in range(len(num)): 
                current = max(num[i]+prev2, prev1)
                prev2,prev1 = prev1,current

            return (max(prev1,prev2))

        return max(help(nums[:-1]), help(nums[1:]))