class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        buy low sell high
        [10, 1, 5, 6, 7, 1]
          b  s 
          -9


        [3 4 5 6 1 7]
         b       s  
        
        high = 0
        iterate left to right 
        if its negative or zero then we can just move to right 
        2 pointer method here for buy and sell values
        
        edge cases
            if we find a profit how do we know to keep going and sell in future day?
            maybe move b right if negative then s = b + 1 
        
        
        [2, 1, 4]
            b  s
        r = 0         
        """
        record = 0
        b, s = 0, 1
        if len(prices) < 2:
            return 0

        while s < len(prices):
            buy = prices[b]
            sell = prices[s]

            profit = sell - buy
            if profit < 0:
                b = s
                s = b + 1
                continue

            record = max(record, profit)
            s += 1
        return record
        













        