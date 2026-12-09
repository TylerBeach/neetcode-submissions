class Solution:
    def hammingWeight(self, n: int) -> int:
        # take the right most bit, & it, check if its 1 then increment if it is
        # then shift right 1 and repeat until number is 0
        # bits in byte is FF which is 0000 0000 8 so four F's is 32 bits
        count = 0

        for i in range(32):
            right_bit = n & 1
            if right_bit == 1:
                count += 1
            n = n >> 1

        return count