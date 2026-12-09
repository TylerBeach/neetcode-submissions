"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        busy = [0] * 1_000_000

        for interval in intervals:
            for hour in range(interval.start, interval.end):
                if busy[hour] == 1:
                    return False
                busy[hour] = 1
        
        return True