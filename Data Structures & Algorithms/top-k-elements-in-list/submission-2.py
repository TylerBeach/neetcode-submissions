class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # map appraoch with counts for each 
        # o(n) space and time 

        # then itearte through grab top k which is linear oops 

        counter = {}


        for num in nums:
            if num in counter:
                counter[num] += 1 
            else:
                counter[num] = 1 

        solution = []
        for num, count in counter.items():
            solution.append([count, num])
        solution.sort()

        answer = []
        while len(answer) < k:
            answer.append(solution.pop()[1])

        return answer