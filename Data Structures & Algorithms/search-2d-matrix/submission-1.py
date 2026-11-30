class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary search in the array 
        row = 0

        for i in range(len(matrix)):
            if matrix[i][-1] >= target:
                row = i
                break
        print("Row is ", row)
        arr = matrix[row]

        l, r = 0, len(arr)-1

        while l <= r:
            middle = (l + r) // 2
            print(l, middle, r)
            if arr[middle] == target:
                return True

            if arr[l] < target:
                l = middle + 1
            elif arr[r] > target:
                r = middle - 1

        return False