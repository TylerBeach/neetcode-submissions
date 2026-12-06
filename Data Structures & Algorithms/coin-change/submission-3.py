class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        cache = [amount + 1] * (amount + 1)  # cache of 0 to amount 
        # fill cache if we can 
        cache[0] = 0

        # now we have a look up table for each of the coins 
        # bottom up approach with record 
        for a in range(1, amount+1):
            # work bottom up 1 to n+1
            for coin in coins:
                if a - coin >= 0:
                    cache[a] = min(cache[a], 1 + cache[a - coin])
                    # min of current value which is init to highest
                    # or 1 coin + the next calculation
                    # think the 1 here as this coin was used so add 1 coin 
                    # then continue calculating the coins 
        
        # if the cache contains the value we initialized to then we didnt find solution for it
        if cache[amount] == amount + 1:
            return -1

        return cache[amount]




