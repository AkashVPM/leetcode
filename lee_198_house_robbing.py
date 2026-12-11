class Solution:

      # recrussion function
      def rob(self, nums: list[int]) -> int:
            
            def helper(i): 
                  if i == 0: 
                        return nums[0]
                  if i == 1: 
                        return max(nums[0], nums[1])
                  
                  return max(nums[i]+helper(i-2), helper(i-1))
                  
            return helper(len(nums)-1)
      

      def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1: 
            return nums[0]
        if n == 2: 
            return max(nums[0], nums[1])
        
        max_money = {0: nums[0], 1:max(nums[0], nums[1])}

        def helper(i): 
            if i in max_money: 
                return max_money[i]

            else:
                max_money[i] = max(nums[i]+helper(i-2), helper(i-1))
                return max_money[i]
        
        return helper(n-1)

      def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1: 
            return nums[0]
        if n == 2: 
            return max(nums[0], nums[1])
        
        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2,n): 
            dp[i] = max(nums[i]+dp[i-2], dp[i-1])
        
        return dp[n-1]
