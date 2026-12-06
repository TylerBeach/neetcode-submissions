class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}


        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in map:
                return [map[compliment], i]
            map[nums[i]] = i 
        return False






        """
        We need 2 numbers that add up to target 
        We can iterate through Left to Right
        If we seen the number add it to the map
        Use the map to find the other pair for the curren tnumber if we have seen it

        Example 

        target = 7
        [3, 4, 5, 6]
            ^

        {3}
        target - 4 
        7 - 4 = 3 --- 3 in map? yes return the value of key 3 which is index 
        so we return i and map[3]



        if 3 not in map add 3
        then do target - 3 which is 4 
        check if 4 in the map
        if not cont - we added 3 so we have it for future
        """