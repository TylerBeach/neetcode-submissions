class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pass


        """
        1 2 3 4 

        [(1)(2*3*4)], [(1*1)*(3*4)], [(1*1*2)*(4)], [(1*1*2*3)()]
        1 | 24         1 | 12         2 | 4         6 | 1 
        pre = 1
        [0] = pre 
        pre *= [0]


        1 2 3 4 
        pre=24
        [24, 12, 8, 6]
        post=24

        """

        sol = [1] * (len(nums))

        pre = 1 
        for i in range(len(nums)):
            sol[i] = pre
            pre *= nums[i]

        post = 1 
        for i in range(len(nums)-1, -1, -1):
            sol[i] *= post
            post *= nums[i]
        return sol