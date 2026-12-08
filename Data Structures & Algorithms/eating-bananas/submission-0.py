class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left, right = 1, max(piles)
        record = right

        while left <= right:
            # our middle of the pack k
            k = left + (right - left) // 2

            # get the hours for this k
            time = 0
            for b in piles:
                time += math.ceil(float(b) / k)
            if time <= h:
                record = k
                right = k - 1
            else:
                left = k + 1
        return record
            