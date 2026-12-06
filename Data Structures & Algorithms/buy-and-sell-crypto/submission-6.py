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
        """
        record = 0
        b = 0
        if len(prices) < 2:
            return 0


        while b < len(prices)-1:
            buy = prices[b]

            for s in range(b, len(prices)):
                sell = prices[s]
                profit = sell - buy
                if profit < 0:
                    b = s
                    buy = prices[b]
                    

                record = max(record, profit)            
            b += 1
            
        return record

        