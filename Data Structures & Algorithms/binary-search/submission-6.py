class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # nums=[-1,0,2,4,6,8]
        #              l   r 
        # target=4
        # LR    3 5
        # M 4 
        left, right = 0, len(nums)-1

        while left <= right:
            middle = left + ((right - left) // 2)

            if nums[middle] == target:
                return middle

            elif nums[middle] > target:
                # target to left
                right = middle - 1
            elif nums[middle] < target:
                left = middle + 1

        return -1