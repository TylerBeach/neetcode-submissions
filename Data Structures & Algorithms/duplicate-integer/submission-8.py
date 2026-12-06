class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # with no set 

        nums.sort()
        l, r = 0, 1
        if len(nums) < 2:
            return False

        while r < len(nums):
            if nums[l] == nums[r]:
                return True
            l += 1
            r += 1
        return False