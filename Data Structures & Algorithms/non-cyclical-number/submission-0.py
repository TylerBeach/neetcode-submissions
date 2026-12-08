class Solution:
    def isHappy(self, n: int) -> bool:
        

        # 32 

        # 9 + 4 = 13 
        # 1 + 9 = 10 
        # 1 + 0 = 1

        # 101 
        # 1 + 1 = 2
        # 4
        # 16 
        # 1 36 = 37
        # 9 48 = 58
        # 25 64 = 89
        # 64 81 = 145
        # 1 16 25 = 42
        # 16 4 = 20 
        # 4 
        def intToDigitsSquared(num):
            total = 0
            digits = [int(d) for d in str(num)]
            for dig in digits:
                total += dig**2
            return total

        seen = set()
        val = n 
        seen.add(val)
        while True:
            seen.add(val)
            val = intToDigitsSquared(val)
            if val == 1:
                return True
            elif val in seen:
                return False    

        return False
        

