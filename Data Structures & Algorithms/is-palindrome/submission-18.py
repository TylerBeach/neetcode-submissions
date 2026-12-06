class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        intuition tells me to do left right = 0, len(s)
        walk inwards looking for matches

        issues:
            1. case insensitive 
            2. ignore non alphanumeric
                might need to walk right or left more than one of them
            3. odd/even middle issues 
                r a a r 
                r a r      sol is do while l <= r to compare middle on the odd ones 

        """

        l, r = 0, len(s)-1

        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while l < r and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1

        return True
         
            
