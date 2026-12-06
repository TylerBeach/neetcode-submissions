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

        s_list = list(s)
        trimmed_list = []
        for char in s_list:
            if char.isalpha():
                trimmed_list.append(char.lower())
            elif char.isdigit():
                trimmed_list.append(char)
        
        l, r = 0, len(trimmed_list)-1

        while l <= r:
            if trimmed_list[l] != trimmed_list[r]:
                return False
            l += 1
            r -= 1

        return True
         
